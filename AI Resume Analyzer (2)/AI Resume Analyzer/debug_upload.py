import io
from pathlib import Path
from app import create_app
from extensions import db
from models.user import User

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
    login_resp = client.post('/login', data={'email': 'jane@example.com', 'password': 'testpassword123'}, follow_redirects=True)
    print('LOGIN_STATUS', login_resp.status_code)
    print('LOGIN_PATH', login_resp.request.path)

    sample_path = Path('sample_resume_upload.pdf')
    with sample_path.open('rb') as fh:
        upload_resp = client.post(
            '/upload-resume',
            data={
                'resume_file': (io.BytesIO(fh.read()), 'sample_resume_upload.pdf'),
                'job_title': 'Python Developer',
                'job_text': 'We need Python, Flask, SQL, Docker, Git, REST API, and deployment experience.'
            },
            content_type='multipart/form-data',
            follow_redirects=True,
        )

    print('UPLOAD_STATUS', upload_resp.status_code)
    print('UPLOAD_PATH', upload_resp.request.path)
    print(upload_resp.get_data(as_text=True)[:4000])
    print('REPORTS', [p.name for p in sorted(Path('reports').glob('report_*.pdf'))])
