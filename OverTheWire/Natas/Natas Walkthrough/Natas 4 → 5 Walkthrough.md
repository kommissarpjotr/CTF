**Level info**
**URL** : http://natas4.natas.labs.overthewire.org/
**username** : natas4
**password** : QryZXc2e0zahULdHrtHxzyYkj59kUxLQ

**Previous level** : [[Natas 3 → 4 Walkthrough]]

After logging in, the main page should look like this:

![[natas4 main.png]]

The source code looks like this :

![[natas4 source.png]]

So the page tells us that the request should be coming from the natas 5 URL.To our advantage we can use a tool like [Burp Suite](https://portswigger.net/burp/communitydownload) or [OWASP ZAP](https://www.zaproxy.org/) to capture modify and send requests. 

We will be using `Burp Suite` because its more user friendly and has a less steep learning curve. We will also need [Foxy Proxy](https://getfoxyproxy.org/) which is a browser extension to let us route our requests to a proxy port to be captured by Burp Suite.

So after installing and setting up both `Burp Suite` and `Foxy Proxy` we fire up Burp. 

![[natas4 Burp dashboeard.png]]

Then we go to the proxy tab and we enable the `intercept` switch to allow request to be captured.

![[natas4 Burp Proxy.png]]

In our browser after we add foxy proxy in our extensions and adding the `8080` port as the proxy, when we click on the `foxy proxy` icon on our browser the following pop-up should come up.

![[natas4 Foxy Proxy.png]]
We can either enable the Proxy option to have all our traffic captured or in the Tab proxy option we enable only the current tab's traffic to pass through the proxy so as burp doesn't fill up with junk requests and not interrupt our work flow. 

After enabling our preferred option we refresh the natas web page and a request should appear in Burp. Just like so :

![[natas4 Burp proxy request.png]]

We can modify the request in the `Request` box in the lower half of Burp.

![[natas4 Burp request editor.png]]

So to make the page think we came from the natas 5 page we can add a `Referer header` to the request but not after the Authorization header so we make a new line and then we write
Referer: http://natas5.natas.labs.overthewire.org/ the request should look something like this :

![[natas4 Burp edited request.png]]

Then we can press the forward button that's right next to the intercept switch :

![[natas4 Burp forward and intercept buttons.png]]

If we go back to the browser page the site should be updated :

![[natas4 final.png]]

And there you have it. Enjoy the next level.