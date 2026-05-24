import os
import requests
from requests.auth import HTTPBasicAuth

def get_confluence_page_by_id(page_id):
    base_url = os.getenv("CONFLUENCE_BASE_URL")
    session_cookie = os.getenv("CONFLUENCE_SESSION_COOKIE")
    if session_cookie:
        url = f"{base_url}/rest/api/content/{page_id}?expand=body.storage"
        cookies = {'JSESSIONID': session_cookie}
        response = requests.get(url, cookies=cookies, verify=False)
        response.raise_for_status()
        data = response.json()
        return {
            "id": data["id"],
            "title": data["title"],
            "content": data["body"]["storage"]["value"]
        }
    else:
        username = os.getenv("CONFLUENCE_USERNAME")
        api_token = os.getenv("CONFLUENCE_API_TOKEN")
        password = os.getenv("CONFLUENCE_PASSWORD")
        auth_value = api_token if api_token else password
        if not auth_value:
            raise ValueError("Set either CONFLUENCE_SESSION_COOKIE, CONFLUENCE_API_TOKEN or CONFLUENCE_PASSWORD in your .env file.")
        url = f"{base_url}/rest/api/content/{page_id}?expand=body.storage"
        from requests.auth import HTTPBasicAuth
        auth = HTTPBasicAuth(username, auth_value)
        response = requests.get(url, auth=auth, verify=False)
        response.raise_for_status()
        data = response.json()
        return {
            "id": data["id"],
            "title": data["title"],
            "content": data["body"]["storage"]["value"]
        }

 