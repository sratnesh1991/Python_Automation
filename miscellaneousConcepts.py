from tokenize import cookie_re

import requests

se = requests.session()
#Authentication

headers = {
    'Authorization': f'Bearer {token}',
    'Accept': 'application/vnd.github+json',
    'X-GitHub-Api-Version': '2022-11-28'
}
se.headers = headers

url = 'https://api.github.com/user'
github_response = se.get(url)
print(github_response.status_code)
print(github_response.json())

url1 = 'https://api.github.com/user/repos'
response = se.get(url1)
print(response.status_code)
print(response.json())

# cookie
cookie = {'visit-month':'February'}
response1 = requests.get('http://rahulshettyacademy.com', cookies=cookie)
print(response1.status_code)
#redirection
print(response1.history)

se = requests.session()
se.cookies.update({'visit-month':'February'})
response2 = se.get('https://httpbin.org/cookies',cookies = {'visit-yesr':'2022'})
print(response2.text)

#redirection
response3 = requests.get('http://rahulshettyacademy.com',allow_redirects=False, cookies=cookie)
print(response3.status_code)
#redirection
print(response3.history)

#timeout
response4 = requests.get('http://rahulshettyacademy.com',allow_redirects=False, cookies=cookie,timeout=1)
print(response4.status_code)

#file attachments
url5 = 'https://petstore.swagger.io/v2/pet/9843217/uploadImage'
files = {'file': open('/home/ratnesh/Pictures/Screenshots/test.png','rb')}
response5 = requests.post(url5, files=files)
print(response5.status_code)
print(response5.text)
