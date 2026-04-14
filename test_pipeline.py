import sys
import os

sys.path.append(os.path.abspath("."))

from modules.parser import parse_resume
from modules.scraper import get_all_internships
from modules.matcher import match_jobs
from modules.scorer import score_jobs


def main():
    print("\n🚀 Internship Automation System\n")

    # STEP 1: Parse Resume
    resume_data = parse_resume("data/resume.pdf")
    skills = resume_data["skills"]

    print("🧠 Your Skills:")
    print(skills)

    # STEP 2: Scrape Internships
    print("\n🌐 Fetching internships...")
    internships = get_all_internships()

    if not internships:
        print("❌ No internships found. Try again.")
        return

    print(f"✅ Found {len(internships)} internships")

    # STEP 3: Match
    matched = match_jobs(skills, internships)

    # STEP 4: Score
    scored = score_jobs(matched)

    # STEP 5: Sort
    scored = sorted(scored, key=lambda x: x["final_score"], reverse=True)

    # STEP 6: Display
    print("\n🔥 Top 10 Internships for You:\n")

    for i, job in enumerate(scored[:10], 1):
        print(f"{i}. {job['title']}")
        print(f"   🏢 {job['company']}")
        print(f"   📍 {job['location']}")
        print(f"   💰 {job['stipend']}")
        print(f"   🎯 Match Score: {job['match_score']}")
        print(f"   ⚡ Final Score: {job['final_score']}")
        print(f"   🔗 {job['link']}")
        print("-" * 60)


if __name__ == "__main__":
    main()