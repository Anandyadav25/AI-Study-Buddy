# 📚 AI Study Buddy

An AI-powered web application built using Django that allows students to upload PDF notes and generate AI-powered summaries.

---

## Features

- 📄 Upload PDF Notes
- 📖 Extract Text from PDFs
- 🤖 AI Summary using Google Gemini
- 💾 Store uploaded PDFs
- 🎓 Student-friendly interface

---

## Tech Stack

- Python
- Django
- SQLite
- Google Gemini API
- PyMuPDF
- HTML
- CSS

---

## Installation

### Clone the repository

```bash
git clone https://github.com/Anandyadav25/AI-Study-Buddy.git
```

### Move into the project

```bash
cd AI-Study-Buddy
```

### Create virtual environment

```bash
python -m venv venv
```

### Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the project

```bash
python manage.py migrate
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

---

## Project Structure

```
AI-Study-Buddy/
│
├── notes/
├── studybuddy/
├── templates/
├── media/
├── README.md
├── requirements.txt
├── manage.py
└── .env
```

---

## Author

**Anand Yadav**