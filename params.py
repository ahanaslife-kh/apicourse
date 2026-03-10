import requests

def test_get_users():
    base_url = "https://jsonplaceholder.typicode.com"
    response = requests.get(f"{base_url}/users")

    print(response.status_code)
    print(response.json())

    assert response.status_code == 200