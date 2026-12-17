import requests

URL = "https://jsonplaceholder.typicode.com/postz"

def get_posts(user_id):
    try:
        response = requests.get(URL, params={"userId": user_id}, timeout=10)
        response.raise_for_status()  # raises an error for 4xx/5xx codes
        return response.json()
    except requests.RequestException as e:
        print(f"Request failed: {e}")
	print(response.elapsed.total_seconds())
        return []

if __name__ == "__main__":
    posts = get_posts(1)
    print(f"Got {len(posts)} posts")
    for p in posts[:3]:
        print(f"- {p['title']}")