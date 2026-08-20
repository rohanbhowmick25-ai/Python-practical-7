import requests
from bs4 import BeautifulSoup

# Step 1: Get the webpage
url = "https://www.facebook.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    # Step 2: Parse the HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 3: Extract information

    # Page title
    title = soup.title
    if title:
        print("Page Title:", title.get_text(strip=True))
    else:
        print("Page Title: Not Found")

    # All headings (h1)
    print("\nHeadings:")
    headings = soup.find_all("h1")

    if headings:
        for heading in headings:
            print("Heading:", heading.get_text(strip=True))
    else:
        print("No H1 headings found.")

    # First 5 links
    print("\nFirst 5 Links:")

    links = soup.find_all("a", href=True)[:5]

    if links:
        for link in links:
            link_text = link.get_text(strip=True)
            link_url = link["href"]

            print("Link Text:", link_text)
            print("URL:", link_url)
            print("-" * 50)
    else:
        print("No links found.")

except requests.exceptions.RequestException as e:
    print("Error while accessing webpage:", e)
print("-By Rohan Bhowmick")
