import requests
from bs4 import BeautifulSoup


def scrape_wikipedia(url: str):
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/120.0 Safari/537.36"
    }

    response = requests.get(url, headers=headers, timeout=10)

    if response.status_code != 200:
        raise Exception(f"Failed to fetch Wikipedia page: {response.status_code}")

    soup = BeautifulSoup(response.text, "lxml")

    title = soup.find("h1").text.strip()

    paragraphs = soup.select("p")
    summary = ""
    for p in paragraphs:
        if p.text.strip():
            summary = p.text.strip()
            break

    sections = []
    for i, heading in enumerate(soup.select("h2")):
        section_title = heading.text.replace("[edit]", "").strip()

        content = []
        for sib in heading.find_next_siblings():
            if sib.name == "h2":
                break
            if sib.name == "p":
                content.append(sib.text.strip())

        if content:
            sections.append({
                "title": section_title,
                "content": " ".join(content)
            })

    return {
        "title": title,
        "summary": summary,
        "sections": sections,
        "raw_html": response.text
    }