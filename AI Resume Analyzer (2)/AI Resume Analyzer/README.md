# AI Resume Analyzer & Job Match System

## Project Description
This project is a Flask-based web application that helps users analyze their resumes against job descriptions. It extracts resume text, compares required skills, calculates an ATS score, identifies missing skills, and suggests improvements to increase matching potential.

## Features
- User registration and login
- Resume upload in PDF format
- Job description input or PDF upload
- Keyword and skill extraction using a predefined skill database
- ATS score calculation
- Missing skills and improvement suggestions
- PDF report generation
- History, profile, and admin dashboard support

## Installation
1. Clone the project folder.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate the virtual environment:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Download spaCy model if needed:
   ```bash
   python -m spacy download en_core_web_sm
   ```

## How to Run
```bash
python app.py
```
Then open your browser at:
```text
http://127.0.0.1:5000/
```

## Folder Structure
- app.py
- config.py
- requirements.txt
- templates/
- static/
- routes/
- models/
- utils/
- uploads/
- reports/

## Screenshots Placeholder
Add screenshots of the landing page, dashboard, upload page, and result page here.

## Future Enhancements
- Improve skill extraction with NLP models
- Add resume parsing for DOCX files
- Add recruiter dashboard and analytics
- Integrate with job boards or APIs

## License
This project is intended for academic learning and demonstration purposes.
