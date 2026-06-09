import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OCEAN_API_KEY")

def get_similar_companies(domain):

    url = "https://api.ocean.io/v3/search/companies"

    headers = {
        "X-Api-Token": API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "size": 10,
        "companiesFilters": {
            "lookalikeDomains": [
                domain
            ]
        }
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    data = response.json()
    print("Total companies returned:", len(data["companies"]))
    similar_companies = []

    for item in data["companies"]:
     domain = item["company"]["domain"]
     similar_companies.append(domain)

    print(similar_companies)

    return similar_companies
