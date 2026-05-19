import os
import requests

SERP_API_KEY = os.getenv("SERP_API_KEY")

def search_web(query):
    try:
        params = {
            "q": query,
            "api_key": SERP_API_KEY,
            "engine": "google"
        }
        resp = requests.get("https://serpapi.com/search", params=params)
        data = resp.json()

        if "answer_box" in data:
            return data["answer_box"].get("answer", data["answer_box"].get("snippet", ""))
        elif "organic_results" in data and data["organic_results"]:
            top_result = data["organic_results"][0]
            return top_result.get("snippet", "No snippet found.")
        else:
            return "No relevant info found online."

    except Exception as e:
        return f"(Web Error): {str(e)}"
