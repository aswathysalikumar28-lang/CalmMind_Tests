# 🧠 CalmMind — Automation Test Suite

Automated end-to-end test suite for **CalmMind**, 
a mental health web application built with Python Flask.

## 📋 Tests Included

| Test File | What it Tests |
|---|---|
| test_homepage.py | Homepage elements and buttons |
| test_dashboard.py | Dashboard title and features |
| test_navigation.py | All sidebar page navigation |
| test_anxiety.py | Anxiety, Mental Health, AI Psychologist pages |
| test_mood.py | Mood Tracker, Self-Care, About, Contact pages |
| test_assessment.py | Start Assessment button flow |
| test_chatbot.py | AI Assistant chatbot functionality |

## 🛠️ Tools Used

- Python 3.14
- Playwright
- pytest
- pytest-html

## ✅ Test Results

- Total Tests: 7
- Passed: 7
- Failed: 0
- Pass Rate: 100%

## 🚀 How to Run Tests

Install dependencies:
pip install playwright pytest pytest-html
python -m playwright install

Run all tests:
py -m pytest

Generate HTML report:
py -m pytest --html=report.html

## 👩‍💻 Developer

Built and tested by Aswathy Salikumar
