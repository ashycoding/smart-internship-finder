from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def prepare_text(user_skills):
    return " ".join(user_skills)


def job_to_text(job):
    return f"{job['title']} {job['company']} {job['location']}".lower()


def semantic_match(user_skills, internships):
    user_text = prepare_text(user_skills)

    job_texts = [job_to_text(job) for job in internships]

    all_texts = [user_text] + job_texts

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(all_texts)

    user_vector = vectors[0]
    job_vectors = vectors[1:]

    similarities = cosine_similarity(user_vector, job_vectors)[0]

    matched_jobs = []

    for i, job in enumerate(internships):
        similarity_score = similarities[i]

        job["match_score"] = round(similarity_score * 5, 2)

        matched_jobs.append(job)

    return matched_jobs
