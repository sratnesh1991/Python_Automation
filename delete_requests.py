import requests

delete_response = requests.post('http://216.10.245.166/Library/DeleteBook.php', json={
"ID" : "ratnesh111R121"},headers={"Content-Type":"application/json"},
)

json_response = delete_response.json()
print(type(json_response))
print(json_response)