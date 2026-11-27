
import requests
import logging


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


def fetch_posts():
    url = "https://jsonplaceholder.typicode.com/posts"

    try:
        logging.info("Fetching posts from API...")

        # Send GET request with timeout
        response = requests.get(url, timeout=10)

        # Check for unsuccessful HTTP status
        response.raise_for_status()

        posts = response.json()

        # Select the first five posts
        documents = []

        for post in posts[:5]:
            title = post.get("title", "")
            content = post.get("body", "")

            document = {
                "doc_id": post.get("id"),
                "title": title,
                "content": content,
                "word_count": len((title + " " + content).split())
            }

            documents.append(document)

        logging.info("Successfully fetched %d documents.", len(documents))
        return documents

    except requests.exceptions.Timeout:
        logging.error("The API request timed out.")

    except requests.exceptions.ConnectionError:
        logging.error("Could not connect to the API.")

    except requests.exceptions.HTTPError as error:
        logging.error("HTTP error occurred: %s", error)

    except requests.exceptions.RequestException as error:
        logging.error("API request failed: %s", error)

    except ValueError:
        logging.error("Could not decode API response as JSON.")

    # Fallback mock documents if API fails
    logging.warning("Using fallback mock documents.")

    mock_documents = [
        {
            "doc_id": 101,
            "title": "VPN Password Reset",
            "content": "Users can reset their VPN password through the IT portal.",
            "word_count": 12
        },
        {
            "doc_id": 102,
            "title": "Leave Policy",
            "content": "Employees should contact HR to learn about leave policies.",
            "word_count": 11
        }
    ]

    return mock_documents


if __name__ == "__main__":
    results = fetch_posts()

    print("\nFetched Documents:")

    for document in results:
        print(document)
