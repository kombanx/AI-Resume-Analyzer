from pathlib import Path
from reportlab.pdfgen import canvas

path = Path(r'C:\Users\avina\OneDrive\Documents\AI Resume Analyzer\sample_resume.pdf')
c = canvas.Canvas(str(path))
c.drawString(100, 750, 'John Doe')
c.drawString(100, 730, 'Python Flask SQL HTML CSS JavaScript Git')
c.drawString(100, 710, 'Built REST API using Flask and SQLAlchemy.')
c.save()
print(path)
