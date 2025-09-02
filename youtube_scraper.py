from googleapiclient.discovery import build

def fetch_youtube_results(query, api_key, max_results=15):
    youtube = build('youtube', 'v3', developerKey=api_key)
    search_response = youtube.search().list(q=query, part='snippet', maxResults=max_results).execute()
    results = []
    for item in search_response['items']:
        video_id = item['id']['videoId']
        video_title = item['snippet']['title']
        results.append({"video_id": video_id, "title": video_title})
    return results
