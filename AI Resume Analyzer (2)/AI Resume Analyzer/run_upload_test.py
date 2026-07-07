from app import create_app
from extensions import db
from models.user import User
from pathlib import Path
import io

app = create_app()
app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)

with app.app_context():
    db.drop_all()
    db.create_all()
    user = User(full_name='Jane Doe', email='jane@example.com')
    user.set_password('testpassword123')
    db.session.add(user)
    db.session.commit()

    client = app.test_client()
    login = client.post('/login', data={'email': 'jane@example.com', 'password': 'testpassword123'}, follow_redirects=True)
    print('LOGIN', login.status_code, login.request.path)

    sample = Path('sample_resume_upload.pdf')
    with sample.open('rb') as fh:
        resp = client.post(
            '/upload-resume',
            data={
                'resume_file': (io.BytesIO(fh.read()), 'sample_resume_upload.pdf'),
                'job_title': 'Python Developer',
                'job_text': 'Need Python Flask SQL Docker Git REST API experience.'
            },
            content_type='multipart/form-data',
            follow_redirects=True,
        )

    print('UPLOAD', resp.status_code)
    print(resp.get_data(as_text=True)[:2000])
    reports = sorted(Path('reports').glob('report_*.pdf'))
    print('REPORTS', [p.name for p in reports])
