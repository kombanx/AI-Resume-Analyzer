import io
import os
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

from app import create_app
from extensions import db
from models.user import User


app = create_app()
app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)


def build_sample_pdf(path: Path) -> None:
    c = canvas.Canvas(str(path), pagesize=letter)
    c.setFont('Helvetica', 12)
    c.drawString(72, 750, 'Jane Doe')
    c.drawString(72, 730, 'Python Developer')
    c.drawString(72, 710, 'Skills: Python, Flask, SQL, Docker, Git, REST API')
    c.drawString(72, 690, 'Experience: Built Flask APIs, data pipelines, and deployment automation.')
    c.save()


with app.app_context():
    db.drop_all()
    db.create_all()

    user = User(full_name='Jane Doe', email='jane@example.com')
    user.set_password('testpassword123')
    db.session.add(user)
    db.session.commit()

    client = app.test_client()

    login_resp = client.post(
        '/login',
        data={'email': 'jane@example.com', 'password': 'testpassword123'},
        follow_redirects=True,
    )
    print('LOGIN_STATUS', login_resp.status_code)
    print('LOGIN_LOCATION', login_resp.request.path)

    sample_pdf_path = Path(app.root_path) / 'uploads' / 'sample_resume.pdf'
    build_sample_pdf(sample_pdf_path)

    with open(sample_pdf_path, 'rb') as fh:
        upload_resp = client.post(
            '/upload-resume',
            data={
                'resume_file': (io.BytesIO(fh.read()), 'sample_resume.pdf'),
                'job_title': 'Python Developer',
                'job_text': 'We need Python, Flask, SQL, Docker, Git, REST API, and deployment experience.',
            },
            content_type='multipart/form-data',
            follow_redirects=True,
        )

    print('UPLOAD_STATUS', upload_resp.status_code)
    print('UPLOAD_BODY_SNIPPET', upload_resp.get_data(as_text=True)[:800])

    report_dir = Path(app.config['REPORT_FOLDER'])
    generated_reports = sorted(report_dir.glob('report_*.pdf'))
    print('REPORTS', [p.name for p in generated_reports])

    if upload_resp.status_code != 200:
        raise SystemExit(1)
    if not generated_reports:
        raise SystemExit(2)

    print('WORKFLOW_OK')
