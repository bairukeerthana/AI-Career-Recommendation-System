# AI Career Recommendation System

A Streamlit web app that recommends career paths based on a student's skills. It ranks careers, highlights matching skills, and suggests what to learn next.

## Features

- Student profile with optional name and education level
- Career recommendations ranked by skill match
- Matched and missing skills for each career
- Suggested learning roadmap for the top match
- Downloadable career report

## Technologies

- Python
- Streamlit

## Project Structure

```text
AI-Career-Recommendation/
├── app.py
├── requirements.txt
└── README.md
```

## How to Run

Open the project folder in VS Code. Open **Terminal > New Terminal** and run:

```powershell
python -m pip install -r requirements.txt
```

Then start the app:

```powershell
python -m streamlit run app.py
```

Open the local URL shown in the terminal in your browser.

## Example

Enter these skills in the app:

```text
Python, SQL, Machine Learning, Pandas
```

Click **Recommend Careers** to see your matches.

## How Matching Works

The app compares your skills with predefined skill lists for 10 careers.

**Match score = (Matched skills / Listed skills) × 100**

The score measures skill coverage, not your chances of getting hired. Education appears in the profile but does not affect the ranking.

This version uses rule-based matching. It does not require an API key or a trained AI model.