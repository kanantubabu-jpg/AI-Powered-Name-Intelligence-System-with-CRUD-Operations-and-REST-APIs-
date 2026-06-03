import logging
from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, send_file
from sqlalchemy import or_

from models import db, User, NameHistory
from services.gender_service import predict_gender
from services.nationality_service import get_nationality
from services.export_service import export_users_excel, export_users_pdf

main_bp = Blueprint('main', __name__)
api_bp = Blueprint('api', __name__, url_prefix='/api')


def log_activity(message):
    logging.info(message)


@main_bp.route('/')
def home():
    return redirect(url_for('main.user_list'))


@main_bp.route('/users')
def user_list():
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '', type=str)

    query = User.query.order_by(User.created_at.desc())
    if search:
        query = query.filter(or_(User.name.ilike(f'%{search}%'), User.gender.ilike(f'%{search}%'), User.nationality.ilike(f'%{search}%')))

    pagination = query.paginate(page=page, per_page=8, error_out=False)
    users = pagination.items

    return render_template(
        'index.html',
        users=users,
        pagination=pagination,
        search=search,
        title='User Management'
    )


@main_bp.route('/users/add', methods=['GET', 'POST'])
def add_user():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        if not name:
            flash('Please enter a name before submitting.', 'warning')
            return redirect(url_for('main.add_user'))

        gender = predict_gender(name)
        nationality = get_nationality(name)

        user = User(
            name=name,
            gender=gender,
            nationality=nationality,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        db.session.add(user)
        db.session.commit()

        log_activity(f'User added: {name} ({gender}/{nationality})')
        flash('User added successfully.', 'success')
        return redirect(url_for('main.user_list'))

    return render_template('add_user.html', title='Add User')


@main_bp.route('/users/edit/<int:user_id>', methods=['GET', 'POST'])
def edit_user(user_id):
    user = User.query.get_or_404(user_id)

    if request.method == 'POST':
        new_name = request.form.get('name', '').strip()
        new_gender = request.form.get('gender', '').strip()
        new_nationality = request.form.get('nationality', '').strip()

        if not new_name:
            flash('Name cannot be empty.', 'warning')
            return redirect(url_for('main.edit_user', user_id=user_id))

        if user.name != new_name:
            history = NameHistory(
                user_id=user.id,
                old_name=user.name,
                new_name=new_name,
                changed_at=datetime.utcnow()
            )
            db.session.add(history)
            user.name = new_name
            log_activity(f'User updated: {user_id} renamed from {history.old_name} to {history.new_name}')
            if not new_gender:
                new_gender = predict_gender(new_name)
            if not new_nationality:
                new_nationality = get_nationality(new_name)
        elif not new_gender:
            new_gender = user.gender
        elif not new_nationality:
            new_nationality = user.nationality

        if new_gender:
            user.gender = new_gender
        if new_nationality:
            user.nationality = new_nationality

        user.updated_at = datetime.utcnow()
        db.session.commit()
        flash('User record updated successfully.', 'success')
        return redirect(url_for('main.user_list'))

    return render_template('edit_user.html', user=user, title='Edit User')


@main_bp.route('/users/delete/<int:user_id>')
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()

    log_activity(f'User deleted: {user.name} ({user.id})')
    flash('User deleted successfully.', 'success')
    return redirect(url_for('main.user_list'))


@main_bp.route('/history')
def name_history():
    history_items = NameHistory.query.order_by(NameHistory.changed_at.desc()).limit(50).all()
    return render_template('history.html', history=history_items, title='Name History')


@main_bp.route('/export/excel')
def export_excel():
    users = User.query.order_by(User.created_at.desc()).all()
    file_path = export_users_excel(users)
    return send_file(file_path, as_attachment=True)


@main_bp.route('/export/pdf')
def export_pdf():
    users = User.query.order_by(User.created_at.desc()).all()
    file_path = export_users_pdf(users)
    return send_file(file_path, as_attachment=True)


@api_bp.route('/users', methods=['GET'])
def api_get_users():
    users = User.query.order_by(User.created_at.desc()).all()
    return jsonify([user.to_dict() for user in users])


@api_bp.route('/users/<int:user_id>', methods=['GET'])
def api_get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict())


@api_bp.route('/users', methods=['POST'])
def api_create_user():
    payload = request.get_json() or {}
    name = payload.get('name', '').strip()
    if not name:
        return jsonify({'error': 'Name is required.'}), 400

    gender = predict_gender(name)
    nationality = get_nationality(name)

    user = User(
        name=name,
        gender=gender,
        nationality=nationality,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )
    db.session.add(user)
    db.session.commit()
    log_activity(f'API user created: {name}')
    return jsonify(user.to_dict()), 201


@api_bp.route('/users/<int:user_id>', methods=['PUT'])
def api_update_user(user_id):
    user = User.query.get_or_404(user_id)
    payload = request.get_json() or {}
    new_name = payload.get('name', '').strip()
    if not new_name:
        return jsonify({'error': 'Name is required.'}), 400

    if user.name != new_name:
        history = NameHistory(
            user_id=user.id,
            old_name=user.name,
            new_name=new_name,
            changed_at=datetime.utcnow()
        )
        db.session.add(history)
        user.name = new_name
        user.gender = predict_gender(new_name)
        user.nationality = get_nationality(new_name)

    user.updated_at = datetime.utcnow()
    db.session.commit()
    log_activity(f'API user updated: {user_id}')
    return jsonify(user.to_dict())


@api_bp.route('/users/<int:user_id>', methods=['DELETE'])
def api_delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    log_activity(f'API user deleted: {user_id}')
    return jsonify({'status': 'deleted'})
