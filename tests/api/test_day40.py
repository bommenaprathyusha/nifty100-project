import requests

BASE = "http://127.0.0.1:8000"

ENDPOINTS = [
    "/",
    "/health",
    "/companies",
    "/financial_ratios",
    "/clusters",
    "/top_roe",
]

print("=" * 60)
print("DAY 40 API TEST")
print("=" * 60)

for endpoint in ENDPOINTS:

    try:
        response = requests.get(BASE + endpoint)

        print(
            endpoint,
            "->",
            response.status_code
        )

    except Exception as e:

        print(endpoint, "FAILED", e)