from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from extensions import db
from models.user import User, ResumeAnalysis

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


def admin_required(func):
    from functools import wraps

    @wraps(func)
    def decorated_view(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash('Admin access required.', 'danger')
            return redirect(url_for('index'))
        return func(*args, **kwargs)

    return decorated_view


@admin_bp.route('/')
@login_required
@admin_required
def admin_dashboard():
    users = User.query.all()
    analyses = ResumeAnalysis.query.all()
    return render_template('admin_dashboard.html', users=users, analyses=analyses)


@admin_bp.route('/users/<int:user_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    flash('User deleted.', 'success')
    return redirect(url_for('admin.admin_dashboard'))
