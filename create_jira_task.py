import requests
from requests.auth import HTTPBasicAuth
import json

def handle(data):
    JIRA_DOMAIN = "http://jira.ab.loc"
    USERNAME = "ab190797lsv"
    PASSWORD = "serglapikL1!"

    project_key = data.get("project_key", "TEST")
    summary = data.get("summary", "Test Summary")
    description = data.get("description", "Test Description")
    issue_type = data.get("issue_type", "Task")

    url = f"{JIRA_DOMAIN}/rest/api/2/issue"

    payload = {
        "fields": {
            "project": {
                "key": project_key
            },
            "summary": summary,
            "description": description,
            "issuetype": {
                "name": issue_type
            }
        }
    }

    response = requests.post(
        url,
        auth=HTTPBasicAuth(USERNAME, PASSWORD),
        headers={"Content-Type": "application/json"},
        data=json.dumps(payload)
    )

    try:
        result = response.json()
    except:
        result = response.text

    data["status"] = response.status_code
    data["response"] = result
    return data