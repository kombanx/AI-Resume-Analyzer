from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from extensions import db
from models.user import ResumeAnalysis


dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/dashboard')
@login_required
def dashboard():
    analyses = ResumeAnalysis.query.filter_by(user_id=current_user.id).order_by(ResumeAnalysis.created_at.desc()).all()

    total_analyses = len(analyses)
    highest_score = max((analysis.ats_score for analysis in analyses), default=0)
    average_score = round(sum(analysis.ats_score for analysis in analyses) / total_analyses, 2) if total_analyses else 0

    return render_template(
        'dashboard.html',
        analyses=analyses[:5],
        total_analyses=total_analyses,
        highest_score=highest_score,
        average_score=average_score,
    )


@dashboard_bp.route('/history')
@login_required
def history():
    search = request.args.get('search', '').strip()
    analyses = ResumeAnalysis.query.filter_by(user_id=current_user.id)

    if search:
        analyses = analyses.filter(ResumeAnalysis.job_title.ilike(f'%{search}%'))

    analyses = analyses.order_by(ResumeAnalysis.created_at.desc()).all()
    return render_template('history.html', analyses=analyses, search=search)


@dashboard_bp.route('/analysis/<int:analysis_id>/delete', methods=['POST'])
@login_required
def delete_analysis(analysis_id):
    analysis = ResumeAnalysis.query.filter_by(id=analysis_id, user_id=current_user.id).first_or_404()
    db.session.delete(analysis)
    db.session.commit()
    return jsonify({'success': True})
