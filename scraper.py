
import requests
import json
import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin

base_url = "https://quotes.toscrape.com/"

headers = {
    "User-Agent": "StudentLearningProject/1.0"
}


# Function to collect quotes from website
def scrape_quotes():

    url = base_url
    quotes = []

    while url:

        try:
            print("Opening:", url)

            response = requests.get(
                url,
                headers=headers,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            all_quotes = soup.select("div.quote")

            for item in all_quotes:

                quote_text = item.select_one("span.text")
                author = item.select_one("small.author")

                if quote_text and author:

                    tags = []

                    for tag in item.select("a.tag"):
                        tags.append(tag.get_text(strip=True))

                    data = {
                        "text": quote_text.get_text(strip=True),
                        "author": author.get_text(strip=True),
                        "tags": tags
                    }

                    quotes.append(data)

            next_page = soup.select_one("li.next a")

            if next_page:
                url = urljoin(url, next_page.get("href"))
                time.sleep(1)
            else:
                url = None

        except requests.exceptions.RequestException as error:

            print("Website error:", error)
            break

    return quotes


# Save data in JSON file
def save_json(quotes):

    with open("quotes.json", "w", encoding="utf-8") as file:

        json.dump(
            quotes,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("JSON file saved successfully.")


# Save data in text file
def save_text(quotes):

    with open("quotes.txt", "w", encoding="utf-8") as file:

        for i, quote in enumerate(quotes, 1):

            file.write("Quote " + str(i) + "\n")
            file.write("Text: " + quote["text"] + "\n")
            file.write("Author: " + quote["author"] + "\n")
            file.write("Tags: " + ", ".join(quote["tags"]) + "\n")
            file.write("-" * 50 + "\n")

    print("Text file saved successfully.")


# Display summary
def show_summary(quotes):

    if not quotes:
        print("No quotes found.")
        return

    authors = {}
    tags = {}

    for quote in quotes:

        author = quote["author"]

        if author in authors:
            authors[author] += 1
        else:
            authors[author] = 1

        for tag in quote["tags"]:

            if tag in tags:
                tags[tag] += 1
            else:
                tags[tag] = 1

    print("\n--- SCRAPING SUMMARY ---")
    print("Total quotes:", len(quotes))

    common_author = max(authors, key=authors.get)
    print("Most frequent author:", common_author)

    if tags:
        common_tag = max(tags, key=tags.get)
        print("Most common tag:", common_tag)


# Main program
def main():

    print("WELCOME TO QUOTE WEB SCRAPER")

    quotes = scrape_quotes()

    if quotes:

        save_json(quotes)
        save_text(quotes)
        show_summary(quotes)

        print("\nScraping completed.")

    else:
        print("No data collected.")


if __name__ == "__main__":
    main()
