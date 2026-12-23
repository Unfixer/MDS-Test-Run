import requests

#function

def get_json(url, params = None, timeout = 30):
    response = requests.get(
        url,
        params = params,
        timeout = 30
    )

    response.raise_for_status()

    return response.json()