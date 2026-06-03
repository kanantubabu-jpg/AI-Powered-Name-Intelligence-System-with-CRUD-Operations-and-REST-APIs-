from collections import Counter
from datetime import datetime, timedelta
from flask import Blueprint, render_template
from sqlalchemy import func

from models import User, NameHistory


dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/dashboard')
def dashboard_view():
    total_users = User.query.count()
    male_users = User.query.filter(User.gender.ilike('%male%')).count()
    female_users = User.query.filter(User.gender.ilike('%female%')).count()

    nationality_data = Counter([user.nationality or 'Unknown' for user in User.query.all()])
    nationality_labels = list(nationality_data.keys())
    nationality_counts = list(nationality_data.values())

    recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()
    recent_history = NameHistory.query.order_by(NameHistory.changed_at.desc()).limit(5).all()

    today = datetime.utcnow().date()
    growth_labels = []
    growth_counts = []
    for days in range(6, -1, -1):
        date = today - timedelta(days=days)
        count = User.query.filter(
            func.date(User.created_at) == date
        ).count()
        growth_labels.append(date.strftime('%b %d'))
        growth_counts.append(count)

    chart_data = {
        'gender_labels': ['Male', 'Female'],
        'gender_counts': [male_users, female_users],
        'nationality_labels': nationality_labels,
        'nationality_counts': nationality_counts,
        'growth_labels': growth_labels,
        'growth_counts': growth_counts
    }

    return render_template(
        'dashboard.html',
        total_users=total_users,
        male_users=male_users,
        female_users=female_users,
        nationality_data=nationality_data,
        recent_users=recent_users,
        recent_history=recent_history,
        chart_data=chart_data,
        title='Dashboard'
    )
