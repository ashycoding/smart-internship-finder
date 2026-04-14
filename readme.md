# 🚀 Smart Internship Finder

An intelligent internship recommendation system that matches your resume with real-world internship opportunities using AI-based semantic matching.

---

## 🎯 Overview

Smart Internship Finder automates the process of discovering relevant internships by:

* Extracting skills from your resume (PDF)
* Scraping internships from multiple platforms
* Matching jobs using semantic similarity (not just keywords)
* Ranking them based on relevance + stipend
* Displaying results in an interactive dashboard

---

## 🔥 Features

### 🧠 Resume Intelligence

* Extracts skills from PDF resumes using `pdfplumber`
* Cleans and structures data for processing

### 🌐 Multi-Platform Scraping

* Fetches internships from Internshala
* Extensible architecture to add more platforms

### 🤖 Semantic Matching (AI-based)

* Uses TF-IDF + Cosine Similarity
* Matches jobs based on meaning, not just keywords

### ⚡ Smart Scoring System

* Combines:

  * Relevance score (semantic match)
  * Stipend value
* Prioritizes best-fit opportunities

### 🎛 Interactive Dashboard (Streamlit)

* Upload resume directly
* Filter by:

  * Minimum stipend
  * Work from home
  * Preferred location
* View top ranked internships

### 📊 Export & Tracking

* Download results as CSV
* Track applied internships (basic implementation)

---

## 🏗 Architecture

```
Resume (PDF)
   ↓
Parser (Skill Extraction)
   ↓
Scraper (Multi-source jobs)
   ↓
Semantic Matcher (TF-IDF)
   ↓
Scorer (Relevance + Stipend)
   ↓
Filters (User preferences)
   ↓
Streamlit UI
```

---

## 🛠 Tech Stack

* **Python**
* **Streamlit** (Frontend)
* **BeautifulSoup + Requests** (Web Scraping)
* **Scikit-learn** (TF-IDF, Cosine Similarity)
* **Pandas** (Data handling)
* **pdfplumber** (Resume parsing)

---

## 📁 Project Structure

```
internship-automation/
│
├── app.py
├── test_pipeline.py
├── requirements.txt
│
├── data/
│   ├── resume.pdf
│   ├── results.csv
│   └── applied_jobs.csv
│
├── modules/
│   ├── parser.py
│   ├── scraper.py
│   ├── matcher.py
│   └── scorer.py
│
└── utils/
    └── helpers.py
```

---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd internship-automation
```

### 2. Create virtual environment

```bash
py -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 4. Run the app

```bash
py -m streamlit run app.py
```

---

## 🧪 Example Workflow

1. Upload your resume
2. Click "Find Internships"
3. View ranked internships
4. Apply using provided links
5. Download results as CSV

---

## 🚧 Challenges Solved

* Handling dynamic HTML structure during scraping
* Removing duplicate job listings
* Improving matching beyond keyword-based approaches
* Designing a scalable modular architecture

---

## 🚀 Future Improvements

* Add LinkedIn / Wellfound scraping
* Use advanced NLP models (Sentence Transformers)
* Store data in a database (PostgreSQL / MongoDB)
* Auto-refresh jobs using schedulers
* User authentication & profile tracking

---

## 💡 Why This Project Stands Out

Unlike basic scraping or resume parsing projects, this system:

* Connects resume → jobs → intelligence
* Uses AI-based semantic matching
* Provides a complete end-to-end product experience
* Is scalable and extensible like real-world systems

---

## 👨‍💻 Author

**Ashok Gangwar**

* LinkedIn: (add link)
* GitHub: (add link)

---

## ⭐ If you like this project

Give it a star ⭐ and share it!

---
