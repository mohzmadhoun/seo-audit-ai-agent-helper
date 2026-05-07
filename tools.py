import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

def normalize_url(url: str) -> str:
    url = url.strip()
    if not urlparse(url).scheme:
        url = f"https://{url}"
    return url

def fetch_website_url(url: str) -> str:
    url = normalize_url(url)
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    return response.text


def clean_text(text):
    return " ".join(text.strip().split())


def extract_homepage_content(html):
    soup = BeautifulSoup(html, "html.parser")

    for tag in soup(["script", "style", "noscript", "svg"]):
        tag.decompose()

    content = {
        "title": clean_text(soup.title.get_text()) if soup.title else "",
        "headings": [],
        "paragraphs": [],
        "links": [],
        "images": [],
        "buttons": [],
        "lists": []
    }

    for heading in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"]):
        text = clean_text(heading.get_text())
        if text:
            content["headings"].append({
                "level": heading.name,
                "text": text
            })

    for paragraph in soup.find_all("p"):
        text = clean_text(paragraph.get_text())
        if text:
            content["paragraphs"].append(text)

    for link in soup.find_all("a"):
        text = clean_text(link.get_text())
        href = link.get("href")

        if text or href:
            content["links"].append({
                "text": text,
                "href": href
            })

    for image in soup.find_all("img"):
        content["images"].append({
            "src": image.get("src"),
            "alt": image.get("alt")
        })

    for button in soup.find_all(["button"]):
        text = clean_text(button.get_text())
        if text:
            content["buttons"].append(text)

    for list_tag in soup.find_all(["ul", "ol"]):
        items = []

        for li in list_tag.find_all("li", recursive=False):
            text = clean_text(li.get_text())
            if text:
                items.append(text)

        if items:
            content["lists"].append({
                "type": list_tag.name,
                "items": items
            })

    return content


def get_homepage_content_json(url):
    html = fetch_website_url(url)
    content = extract_homepage_content(html)
    return content
