import requests

head={
    'Content-Type': 'application/json',
    'Authorization': 'Bearer 54c9398fc09215fb46f78722c7513b0d2cce1e16802d568bf156e7598da97d72'
}

body={
  "name": "Hanzze",
  "gender": "female",
  "email": "hanzz19345@gmail.com",
  "status": "active"
}
url='https://gorest.co.in/public/v2/users'
response=requests.post(url,json=body,headers=head)
print(response.json())
assert response.status_code == 201
