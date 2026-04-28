from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup

_HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; LinkVault/1.0)"}


def _og_or_meta(soup: BeautifulSoup, og_prop: str, meta_name: str) -> str:
    tag = soup.find("meta", property=og_prop) or soup.find("meta", attrs={"name": meta_name})
    return (tag.get("content") or "").strip() if tag else ""


def fetch_metadata(url: str) -> dict:
    try:
        resp = requests.get(url, headers=_HEADERS, timeout=10, allow_redirects=True)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        title = (
            _og_or_meta(soup, "og:title", "title")
            or (soup.title.string.strip() if soup.title else "")
            or url
        )
        description = (
            _og_or_meta(soup, "og:description", "description")
            or _og_or_meta(soup, "twitter:description", "twitter:description")
        )
        domain = urlparse(url).netloc
        favicon = f"https://www.google.com/s2/favicons?domain={domain}&sz=64"

        return {
            "title": title[:200],
            "description": description[:400],
            "favicon": favicon,
        }
    except Exception:
        return {"title": url, "description": "", "favicon": ""}
