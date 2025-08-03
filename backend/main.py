from fastapi import FastAPI, Query
import requests
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/google-jobs")
def get_google_jobs(location: str = "Chennai, Tamil Nadu, India"):
    api_url = "https://careers.google.com/api/v3/search/"
    params = {
        "location": location,
        "distance": "50",  # optional
        "language": "en"   # optional
    }
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    try:
        response = requests.get(api_url, headers=headers, params=params)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        return {"error": f"Failed to fetch or parse response: {str(e)}"}

    jobs_list = []

    for job in data.get('jobs', []):
        title = job.get('title', 'No Title')
        locations = job.get('locations', [])
        location_name = locations[0].get('display', 'No Location') if locations else 'No Location'
        apply_url = job.get('applyUrl', '')

        # If applyUrl is missing, fallback to Google Careers main page
        if not apply_url:
            apply_url = "https://careers.google.com/jobs/"

        jobs_list.append({
            "title": title,
            "location": location_name,
            "link": apply_url
        })

    return jobs_list
