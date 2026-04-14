import pdfplumber
import re
from utils.helpers import clean_text

# Expanded + personalized skills database (based on YOUR resume)
SKILLS_DB = [
    # Programming
    "python", "sql",

    # Data Analysis
    "pandas", "numpy", "data analysis", "eda", "data cleaning",
    "statistical analysis", "rfm segmentation",

    # Machine Learning
    "machine learning", "scikit-learn", "recommender systems",
    "model evaluation", "rmse", "tf-idf", "cosine similarity",

    # Visualization
    "power bi", "tableau", "matplotlib", "seaborn", "excel",

    # Tools
    "git", "github", "streamlit", "google colab", "vs code",

    # Concepts from projects
    "dashboard", "data visualization", "api integration",
    "backtesting", "portfolio analysis"
]


def extract_text_from_pdf(pdf_path):
    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            content = page.extract_text()
            if content:
                text += content + " "

    return text.lower()



def extract_skills(text):
    found_skills = set()

    for skill in SKILLS_DB:
        # Match whole words properly
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text):
            found_skills.add(skill)

    return list(found_skills)


def parse_resume(pdf_path):
    text = extract_text_from_pdf(pdf_path)
    text = clean_text(text)

    skills = extract_skills(text)

    return {
        "skills": skills
    }


# Test run
if __name__ == "__main__":
    result = parse_resume("data/resume.pdf")

    print("\nExtracted Skills:")
    print(result["skills"])