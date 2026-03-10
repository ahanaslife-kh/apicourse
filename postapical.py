import requests

header={
    "Accept":"text/html",
    "Content-Type":"application/json",
}
request_payload={
  "id": 39,
  "title": "Ahana api testing course",
  "dueDate": "2026-02-23T11:43:41.561Z",
  "completed": True
}
response=requests.get("https://fakerestapi.azurewebsites.net/api/v1/Activities",
                      headers=header,json=request_payload)
print(response.status_code)
print(response.json())