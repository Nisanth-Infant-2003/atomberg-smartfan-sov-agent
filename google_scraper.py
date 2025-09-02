import requests

def fetch_google_results(query, api_key, cse_id, num_results=15):
    url = f"https://www.googleapis.com/customsearch/v1?q={query}&key={api_key}&cx={cse_id}&num={num_results}"
    resp = requests.get(url).json()
    return [item['snippet'] for item in resp.get('items', [])]
