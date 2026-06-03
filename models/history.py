from datetime import datetime

from models import db


class NameHistory(db.Model):

    __tablename__ = 'name_history'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    old_name = db.Column(db.String(100), nullable=False)
    new_name = db.Column(db.String(100), nullable=False)
    changed_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'old_name': self.old_name,
            'new_name': self.new_name,
            'changed_at': self.changed_at.isoformat() if self.changed_at else None
        }