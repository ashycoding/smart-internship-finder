import requests
from bs4 import BeautifulSoup


URL = "https://internshala.com/internships/data-science-internship/"


def scrape_internshala():
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept-Language": "en-US,en;q=0.9"
    }

    response = requests.get(URL, headers=headers)

    if response.status_code != 200:
        print("Failed to fetch page")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    internships = []
    seen_links = set()

    # flexible selector (covers multiple layouts)
    cards = soup.select("div.individual_internship, div.internship_meta")

    print(f"DEBUG: Found {len(cards)} cards")

    for card in cards:
        try:
            # 🔥 Always get link + title from anchor
            link_tag = card.find("a", href=True)

            if not link_tag:
                continue

            link = "https://internshala.com" + link_tag["href"]

            # remove duplicates
            if link in seen_links:
                continue
            seen_links.add(link)

            # ✅ Reliable title extraction
            title = link_tag.text.strip()

            # other fields
            company_tag = card.select_one(".company-name")
            location_tag = card.select_one(".location_link") or card.select_one(".locations")
            stipend_tag = card.select_one(".stipend")

            company = company_tag.text.strip() if company_tag else "N/A"
            location = location_tag.text.strip() if location_tag else "N/A"
            stipend = stipend_tag.text.strip() if stipend_tag else "N/A"

            internships.append({
                "title": title,
                "company": company,
                "location": location,
                "stipend": stipend,
                "link": link
            })

        except Exception:
            continue

    return internships


def scrape_mock_platform():
    # Simulating another platform (like LinkedIn / Wellfound)

    mock_data = [
        {
            "title": "Data Science Intern",
            "company": "StartupX",
            "location": "Work from home",
            "stipend": "₹ 15,000 /month",
            "link": "https://example.com/job1"
        },
        {
            "title": "Machine Learning Intern",
            "company": "AI Labs",
            "location": "Bangalore",
            "stipend": "₹ 20,000 /month",
            "link": "https://example.com/job2"
        },
        {
            "title": "Backend Intern",
            "company": "TechCorp",
            "location": "Delhi",
            "stipend": "₹ 10,000 /month",
            "link": "https://example.com/job3"
        }
    ]

    return mock_data


def get_all_internships():
    internships = []
    seen_links = set()

    internshala_data = scrape_internshala()
    mock_data = scrape_mock_platform()

    for job in internshala_data + mock_data:
        if job["link"] not in seen_links:
            seen_links.add(job["link"])
            internships.append(job)

    return internships


# test run
if __name__ == "__main__":
    data = get_all_internships()

    print(f"\nTotal internships found: {len(data)}\n")

    for job in data[:5]:
        print(job)
        print("-" * 50)