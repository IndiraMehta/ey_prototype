# import requests
# from bs4 import BeautifulSoup

# def scrape_practice_website(url):
#     if not url or "http" not in url:
#         return {"found_phone": False, "found_address": False}

#     resp = requests.get(url, timeout=10)
#     soup = BeautifulSoup(resp.text, "html.parser")
#     text = soup.get_text(" ", strip=True).lower()

#     return {
#         "found_phone": "phone" in text,
#         "found_address": "address" in text
#     }

# import requests
# from bs4 import BeautifulSoup

# def scrape_practice_website(url):
#     result = {
#         "reachable": False,
#         "found_phone": False,
#         "found_address": False
#     }

#     if not url or not url.startswith("http"):
#         return result

#     try:
#         resp = requests.get(
#             url,
#             timeout=10,
#             headers={"User-Agent": "Mozilla/5.0"}
#         )

#         if resp.status_code >= 400:
#             return result

#         result["reachable"] = True

#         soup = BeautifulSoup(resp.text, "html.parser")
#         text = soup.get_text(" ", strip=True).lower()

#         result["found_phone"] = "phone" in text or "contact" in text
#         result["found_address"] = "address" in text or "location" in text

#         return result

#     except Exception:
#         return result
import requests
from bs4 import BeautifulSoup
from requests.exceptions import RequestException

def scrape_practice_website(url):
    result = {
        "reachable": False,
        "found_phone": False,
        "found_address": False
    }

    if not url or not isinstance(url, str):
        return result

    if not url.startswith("http"):
        return result

    try:
        resp = requests.get(
            url,
            timeout=2,  # 🔥 short timeout = safe pipeline
            headers={"User-Agent": "Mozilla/5.0"}
        )

        if resp.status_code >= 400:
            return result

        result["reachable"] = True

        soup = BeautifulSoup(resp.text, "html.parser")
        text = soup.get_text(" ", strip=True).lower()

        result["found_phone"] = "phone" in text or "contact" in text
        result["found_address"] = "address" in text or "location" in text

        return result

    except RequestException:
        return result
