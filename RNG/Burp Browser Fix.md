You need to find the chrome-sandbox binary bundled with your burp suite :

```bash
find ~ -type f -name "chrome-sandbox"
```

result should be something like this :

```
/home/YourUser/BurpSuitePro/burpbrowser/126.0.6478.55/chrome-sandbox`
```

**It depends where you installed your burp :)**

then :

```bash
sudo chown root:root /home/YourUser/BurpSuitePro/burpbrowser/126.0.6478.55/chrome-sandbox
sudo chmod 4755 /home/YourUser/BurpSuitePro/burpbrowser/126.0.6478.55/chrome-sandbox`
```

Enjoy !