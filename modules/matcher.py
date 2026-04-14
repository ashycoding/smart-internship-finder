from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def match_jobs(user_skills, internships):
    if not internships or not user_skills:
        for job in internships:
            job["match_score"] = 0.0
        return internships

    user_string = " ".join(user_skills).lower()

    # Precompute job strings
    job_strings = []
    for job in internships:
        job_str = f"{job['title']} {job['company']} {job['location']}".lower()
        job_strings.append(job_str)

    documents = [user_string] + job_strings

    # Compute TF-IDF
    vectorizer = TfidfVectorizer()
    try:
        tfidf_matrix = vectorizer.fit_transform(documents)
        cosine_sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()
    except ValueError:
        # Fallback if vocabulary is entirely empty
        cosine_sim = [0] * len(internships)

    matched_jobs = []
    for i, job in enumerate(internships):
        sim_score = cosine_sim[i]
        job["match_score"] = round(sim_score * 5, 2)
        matched_jobs.append(job)

    return matched_jobs


# Test run
if __name__ == "__main__":
    # dummy test data
    user_skills = ["python", "sql", "machine learning"]

    internships = [
        {"title": "Python Data Science Intern", "company": "ABC", "location": "Remote"},
        {"title": "Marketing Intern", "company": "XYZ", "location": "Delhi"}
    ]

    result = match_jobs(user_skills, internships)

    for job in result:
        print(job)