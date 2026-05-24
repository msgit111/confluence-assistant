import os
import requests

def get_md_files():
    #org_url = os.getenv("AZURE_DEVOPS_ORG_URL")
    #project = os.getenv("AZURE_DEVOPS_PROJECT")
    #repo = os.getenv("AZURE_DEVOPS_REPO")
    #pat = os.getenv("AZURE_DEVOPS_PAT")
    #auth = requests.auth.HTTPBasicAuth('', pat)

    # List all items in the repo
    url = f"{org_url}/{project}/_apis/git/repositories/{repo}/items?"
    resp = requests.get(url, auth=auth)
    resp.raise_for_status()
    items = resp.json()['value']

    md_files = [item for item in items if item['path'].endswith('.md') and item['gitObjectType'] == 'blob']
    file_contents = []
    for file in md_files:
        file_url = f"{org_url}/{project}/_apis/git/repositories/{repo}/items?path={file['path']}&api-version=7.0&includeContent=true"
        file_resp = requests.get(file_url, auth=auth)
        file_resp.raise_for_status()
        file_contents.append({'path': file['path'], 'content': file_resp.text})
    return file_contents
