import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, send_file, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from extensions import db, csrf
from models.user import ResumeAnalysis
from utils.pdf_reader import extract_text_from_pdf
from utils.text_cleaner import clean_text
from utils.skill_match import extract_skills, compare_skills, generate_suggestions
from utils.ats_score import calculate_ats_score
from utils.report_generator import generate_pdf_report


resume_bp = Blueprint('resume', __name__)

@resume_bp.route('/upload-resume', methods=['GET', 'POST'])
@csrf.exempt
@login_required
def upload_resume():
    
    print(">>> upload_resume() called, method =", request.method)
    if request.method == 'POST':
        
        resume_file = request.files.get('resume_file')
        job_text = request.form.get('job_text', '').strip()
        job_file = request.files.get('job_file')

        if not resume_file or resume_file.filename == '':
            flash('Please upload a resume PDF.', 'danger')
            return redirect(url_for('resume.upload_resume'))

        if not resume_file.filename.lower().endswith('.pdf'):
            flash('Resume must be a PDF file.', 'danger')
            return redirect(url_for('resume.upload_resume'))

        if resume_file.content_length and resume_file.content_length > 5 * 1024 * 1024:
            flash('Resume file is too large. Maximum size is 5 MB.', 'danger')
            return redirect(url_for('resume.upload_resume'))

        resume_filename = secure_filename(resume_file.filename)
        resume_path = os.path.join(current_app.config['UPLOAD_FOLDER'], resume_filename)
        resume_file.save(resume_path)

        try:
            resume_text = extract_text_from_pdf(resume_path)
        except Exception:
            resume_text = ''
        resume_text = clean_text(resume_text)

        job_description = job_text
        if job_file and job_file.filename:
            job_path = os.path.join(current_app.config['UPLOAD_FOLDER'], secure_filename(job_file.filename))
            job_file.save(job_path)
            try:
                job_description = extract_text_from_pdf(job_path)
            except Exception:
                job_description = ''

        job_description = clean_text(job_description)
        job_title = request.form.get('job_title', 'Software Developer').strip() or 'Software Developer'

        resume_skills = extract_skills(resume_text)
        job_skills = extract_skills(job_description)
        matched_skills, missing_skills = compare_skills(resume_skills, job_skills)
        ats_score = calculate_ats_score(len(matched_skills), len(job_skills))
        suggestions = generate_suggestions(missing_skills)

        analysis = ResumeAnalysis(
            user_id=current_user.id,
            resume_filename=resume_filename,
            job_title=job_title,
            ats_score=ats_score,
            matched_skills=','.join(matched_skills),
            missing_skills=','.join(missing_skills),
            suggestions=' | '.join(suggestions),
        )
        db.session.add(analysis)
        db.session.commit()

        os.makedirs(current_app.config['REPORT_FOLDER'], exist_ok=True)
        report_path = generate_pdf_report(
            candidate_name=current_user.full_name,
            ats_score=ats_score,
            matched_skills=matched_skills,
            missing_skills=missing_skills,
            suggestions=suggestions,
            report_dir=current_app.config['REPORT_FOLDER'],
            analysis_id=analysis.id,
        )

        return render_template(
            'result.html',
            resume_name=resume_filename,
            job_title=job_title,
            ats_score=ats_score,
            matched_skills=matched_skills,
            missing_skills=missing_skills,
            suggestions=suggestions,
            report_path=report_path,
            analysis_id=analysis.id,
        )

    return render_template('upload_resume.html')


@resume_bp.route('/download-report/<int:analysis_id>')
@login_required
def download_report(analysis_id):
    analysis = ResumeAnalysis.query.filter_by(id=analysis_id, user_id=current_user.id).first_or_404()
    report_name = f"report_{analysis.id}.pdf"
    report_path = os.path.join(current_app.config['REPORT_FOLDER'], report_name)
    if os.path.exists(report_path):
        return send_file(report_path, as_attachment=True, download_name=report_name)
    flash('Report not found.', 'warning')
    return redirect(url_for('dashboard.history'))
