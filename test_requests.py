import requests
from utilities.configurations import *
from utilities.resources import *
import json
url = getConfig()['API']['endpoint']+ApiResources.getBookWithAuthorName
params={'AuthorName':'Rahul sheety'}
response = requests.get(url,
                        params=params,)

# print(response.text)
# print(type(response.text))
# dict_response= json.loads(response.text)
# print(dict_response[0]['isbn'])
# print(type(dict_response))

json_response = response.json()
#print(json_response)
#print(json_response[0]['isbn'])
# assert response.status_code == 200
#
# print(response.headers)
# assert response.headers['Content-Type'] == 'application/json;charset=UTF-8'
# print(response.headers['Content-Type'])
# print(response.cookies)
#
# print(response.status_code)
ActualBook = dict()
for book in json_response:
    ##print(type(book))
    #print(book)
    if book["isbn"] == 'dfd':
        ActualBook = book
        print(ActualBook)

expectedBook = {'book_name': 'Learn RestAssured Automation with Java', 'isbn': 'dfd', 'aisle': '6679'}

assert expectedBook == ActualBook
print(expectedBook)
