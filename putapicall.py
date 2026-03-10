import requests
head={
    "Accept":"text/plain"
}
response= requests.get("https://fakerestapi.azurewebsites.net/api/v1/Activities/12",headers=head)

#print(response.status_code)
print("Before update")
print(response.json())
#assert response.status_code==200

headerPut={
    "Accept":"text/plain",
    "Content-Type":"application/json"
}

requestPayload={
  "id": 14,
  "title": "Jimin",
  "dueDate": "2026-02-24T06:19:13.851Z",
  "completed": True
}

response_put=requests.put("https://fakerestapi.azurewebsites.net/api/v1/Activities/12",
                          headers=headerPut,json=requestPayload)
print("After update")
print(response_put.json())
