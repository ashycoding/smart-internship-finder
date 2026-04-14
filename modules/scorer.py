from utils.helpers import extract_stipend_number



def calculate_final_score(job):
    match_score = job.get("match_score", 0)
    stipend_value = extract_stipend_number(job.get("stipend", ""))

    # normalize stipend
    stipend_score = stipend_value / 10000

    # final_score = (match_score * 2) + (stipend_value / 10000)
    final_score = (match_score * 2) + stipend_score
    
    if match_score < 0.1:
        final_score = -100  # Heavily penalize jobs that match exactly 0 skills

    job["stipend_value"] = stipend_value
    job["final_score"] = round(final_score, 2)

    return job


def score_jobs(jobs):
    scored_jobs = []

    for job in jobs:
        scored_jobs.append(calculate_final_score(job))

    return scored_jobs


# test
if __name__ == "__main__":
    sample_jobs = [
        {"title": "AI Intern", "stipend": "₹ 10,000 - 20,000 /month", "match_score": 2},
        {"title": "Unpaid Intern", "stipend": "Unpaid", "match_score": 3}
    ]

    result = score_jobs(sample_jobs)

    for job in result:
        print(job)