import requests
from payLoad import *
from utilities.configurations import  *
from utilities.resources import *


url = getConfig()['API']['endpoint']+ ApiResources.addBook
headers={"Content-Type":"application/json"}

addBook_response = requests.post(url,json=addBookPayLoad("R123"), headers=headers,
)

json_response = addBook_response.json()
# print(type(json_response))
# print(json_response)
print(json_response)
bookID =  json_response["ID"]
# print(bookID)
# print(addBook_response.headers)
# print(addBook_response.cookies)

url2 = getConfig()['API']['endpoint']+ ApiResources.deleteBook
headers={"Content-Type":"application/json"}
delete_response = requests.post(url2, json={
"ID" : bookID},headers=headers,
)

json_response = delete_response.json()
# print(type(json_response))
print(json_response)

#Authentication
url = 'https://api.github.com/user'
#verify=False
github_response = requests.get(url,  auth=('sratnesh1991', getPassword()))
print(github_response.status_code)


