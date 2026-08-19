import os
import requests
import time

BASE_URL = "https://hiring.tealindia.in/assessments/data-engineer-task-1"

access_token = os.getenv("PORTAL_ACCESS_TOKEN")

if not access_token:
    raise RuntimeError("PORTAL_ACCESS_TOKEN is not set")

session = requests.Session()
session.cookies.set("access_token", access_token)

response = session.get(f"{BASE_URL}/api/session")

if response.status_code != 200:
    raise RuntimeError(f"Session failed: {response.status_code} {response.text}")

session_data = response.json()

session_token = session_data["token"]
page_size = session_data["page_size"]

session.headers.update({
    "X-Session-Token": session_token
})
def get_next_page(session, url, max_retries=5):
    for attempt in range(1, max_retries + 1):
        response = session.post(url)

        if response.status_code == 200:
            return response

        if response.status_code in (502, 503, 504):
            wait_time = 2 ** (attempt - 1)

            print(
                f"Transient error {response.status_code}. "
                f"Retry {attempt}/{max_retries} in {wait_time}s..."
            )

            time.sleep(wait_time)
            continue

        raise RuntimeError(
            f"Next page failed: "
            f"{response.status_code} {response.text}"
        )

    raise RuntimeError(
        f"Next page failed after {max_retries} retries"
    )
captcha = input("Enter CAPTCHA shown in browser: ").strip()

def search_with_retry(session, url, payload, max_retries=5):
    for attempt in range(1, max_retries + 1):
        response = session.post(url, json=payload)

        if response.status_code == 200:
            return response

        if response.status_code in (502, 503, 504):
            wait_time = 2 ** (attempt - 1)

            print(
                f"Search transient error {response.status_code}. "
                f"Retry {attempt}/{max_retries} in {wait_time}s..."
            )

            time.sleep(wait_time)
            continue

        raise RuntimeError(
            f"Search failed: {response.status_code} {response.text}"
        )

    raise RuntimeError(
        f"Search failed after {max_retries} retries"
    )
all_results = []

for query in "0123456789":
    print(f"\nSearching digit: {query}")

    search_response = search_with_retry(
        session,
        f"{BASE_URL}/api/search",
        {
            "q": query,
            "captcha": captcha
        }
    )

    search_data = search_response.json()

    all_results.extend(search_data["results"])

    print(
        f"Page {search_data['page']}: "
        f"{search_data['returned']} records, "
        f"total={search_data['total']}"
    )

    while search_data["has_more"]:
        time.sleep(1)
        next_response = get_next_page(
            session,
            f"{BASE_URL}/api/results/next"
        )

        search_data = next_response.json()

        all_results.extend(search_data["results"])

        print(
            f"Page {search_data['page']}: "
            f"{search_data['returned']} records"
        )

print(f"\nTotal records collected: {len(all_results)}")

import csv

with open("tenders_raw.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "tender_number",
            "title",
            "department",
            "value",
            "publish_date",
            "deadline"
        ]
    )

    writer.writeheader()

    for tender in all_results:
        writer.writerow({
            "tender_number": tender.get("tender_number"),
            "title": tender.get("title"),
            "department": tender.get("department"),
            "value": tender.get("value"),
            "publish_date": tender.get("publish_date"),
            "deadline": tender.get("deadline")
        })

print("CSV created: tenders_raw.csv")