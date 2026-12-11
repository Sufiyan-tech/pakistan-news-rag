
import requests
from bs4 import BeautifulSoup


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 Chrome/131.0 Safari/537.36"
    )
}


def create_result(url, content=None, status="failed", error=None):
    """
    Return a consistent result structure for every extraction attempt.
    """
    return {
        "url": url,
        "content": content,
        "content_length": len(content) if content else 0,
        "status": status,
        "error": error
    }


def extract_article_content(url):
    """
    Fetch and extract the main article text from a news URL.
    """

    # Step 1: Fetch the webpage
    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=20
        )

        response.raise_for_status()

    except requests.HTTPError as error:

        status_code = (
            error.response.status_code
            if error.response is not None
            else None
        )

        print(f"HTTP error while fetching: {url}")
        print("Error:", error)

        if status_code == 403:
            return create_result(
                url,
                status="blocked",
                error=str(error)
            )

        return create_result(
            url,
            status="failed",
            error=str(error)
        )

    except requests.RequestException as error:

        print(f"Request failed: {url}")
        print("Error:", error)

        return create_result(
            url,
            status="failed",
            error=str(error)
        )

    # Step 2: Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 3: Remove unwanted HTML elements
    for element in soup.select(
        "script, style, nav, footer, header, aside"
    ):
        element.decompose()

    # Step 4: Find article section
    article = soup.find("article")

    if not article:
        print("Article section not found:", url)

        return create_result(
            url,
            status="no_article_found",
            error="HTML article element not found"
        )

    # Step 5: Extract paragraphs
    paragraphs = article.find_all("p")

    content = "\n".join(
        paragraph.get_text(" ", strip=True)
        for paragraph in paragraphs
        if paragraph.get_text(strip=True)
    )

    # Step 6: Validate extracted content
    if not content.strip():
        print("No article content extracted:", url)

        return create_result(
            url,
            status="empty_content",
            error="Article element contained no usable paragraphs"
        )

    # Step 7: Return successful result
    print(f"Successfully extracted: {url}")

    return create_result(
        url,
        content=content,
        status="success"
    )
