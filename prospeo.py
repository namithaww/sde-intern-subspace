import requests
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("PROSPEO_API_KEY")

def get_executives(company_domain):
 response = requests.post(
    "https://api.prospeo.io/search-person",
    headers={
        "X-KEY": api_key,
        "Content-Type": "application/json"
    },
    json={
        "page": 1,
        "filters": {
            "company": {
                "websites": {
                    "include": [company_domain]
                }
            }
        }
    }
)
 data = response.json()
 if data.get("error"):
    print(f"Prospeo error for {company_domain}: {data}")
    return []

 executives = []


 for item in data["results"]:
    person = item["person"]

    executives.append({
        "person_id": person["person_id"],
        "name": person["full_name"],
        "role": person["current_job_title"],
        "linkedin": person["linkedin_url"]
    })

 return executives

def enrich_person(person_id):

    response = requests.post(
        "https://api.prospeo.io/enrich-person",
        headers={
            "X-KEY": api_key,
            "Content-Type": "application/json"
        },
        json={
            "data": {
                "person_id": person_id
            }
        }
    )

    data = response.json()

    email = (
    data.get("person", {})
        .get("email", {})
        .get("email")
)

    return email