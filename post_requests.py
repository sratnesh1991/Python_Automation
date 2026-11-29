import requests
from payLoad import *

addBook_response = requests.post('http://216.10.245.166/Library/Addbook.php',json=addBookPayLoad("R123"), headers={"Content-Type":"application/json"},
)

json_response = addBook_response.json()
# print(type(json_response))
# print(json_response)
print(json_response)
bookID =  json_response["ID"]
# print(bookID)
# print(addBook_response.headers)
# print(addBook_response.cookies)


delete_response = requests.post('http://216.10.245.166/Library/DeleteBook.php', json={
"ID" : bookID},headers={"Content-Type":"application/json"},
)

json_response = delete_response.json()
# print(type(json_response))
print(json_response)

