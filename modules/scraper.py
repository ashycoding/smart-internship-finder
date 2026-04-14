import requests
from bs4 import BeautifulSoup


# -------------------------------
# INTERNShala SCRAPER
# -------------------------------
def scrape_internshala():
    url = "https://internshala.com/internships/data-science-internship/"

    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept-Language": "en-US,en;q=0.9"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("Internshala failed")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    internships = []
    seen_links = set()

    cards = soup.select("div.individual_internship, div.internship_meta")

    print(f"Internshala raw cards: {len(cards)}")

    for card in cards:
        try:
            link_tag = card.find("a", href=True)

            if not link_tag:
                continue

            link = "https://internshala.com" + link_tag["href"]

            if link in seen_links:
                continue
            seen_links.add(link)

            title = link_tag.text.strip()

            company_tag = card.select_one(".company-name")
            location_tag = card.select_one(".location_link") or card.select_one(".locations")
            stipend_tag = card.select_one(".stipend")

            company = company_tag.text.strip() if company_tag else "N/A"
            location = location_tag.text.strip() if location_tag else "N/A"
            stipend = stipend_tag.text.strip() if stipend_tag else "Not disclosed"

            internships.append({
                "title": title,
                "company": company,
                "location": location,
                "stipend": stipend,
                "link": link,
                "source": "Internshala"
            })

        except Exception:
            continue

    print(f"Internshala clean jobs: {len(internships)}")
    return internships


# -------------------------------
# WELLFOUND SCRAPER (OPTIONAL)
# -------------------------------
def scrape_wellfound():
    url = "https://wellfound.com/jobs"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            print("Wellfound blocked")
            return []

        soup = BeautifulSoup(response.text, "html.parser")

        jobs = []
        seen_links = set()

        cards = soup.select("div.job-list-item")

        for card in cards[:20]:
            try:
                title_tag = card.select_one("h2")
                company_tag = card.select_one("h3")
                link_tag = card.find("a", href=True)

                if not link_tag:
                    continue

                link = "https://wellfound.com" + link_tag["href"]

                if link in seen_links:
                    continue
                seen_links.add(link)

                jobs.append({
                    "title": title_tag.text.strip() if title_tag else "N/A",
                    "company": company_tag.text.strip() if company_tag else "N/A",
                    "location": "N/A",
                    "stipend": "Not disclosed",
                    "link": link,
                    "source": "Wellfound"
                })

            except:
                continue

        print(f"Wellfound jobs: {len(jobs)}")
        return jobs

    except Exception:
        print("Wellfound failed completely")
        return []


# -------------------------------
# COMBINED FUNCTION
# -------------------------------
def get_all_internships():
    all_jobs = []
    seen_links = set()

    # Internshala (primary)
    internshala_jobs = scrape_internshala()

    # Wellfound (optional)
    wellfound_jobs = scrape_wellfound()

    for job in internshala_jobs + wellfound_jobs:
        if job["link"] not in seen_links:
            seen_links.add(job["link"])
            all_jobs.append(job)

    print(f"Total jobs: {len(all_jobs)}")
    return all_jobs


# -------------------------------
# TEST
# -------------------------------
if __name__ == "__main__":
    data = get_all_internships()

    print("\nSample jobs:\n")

    for job in data[:5]:
        print(job)
        print("-" * 50)
