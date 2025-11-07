**Level info**
**URL** : http://natas22.natas.labs.overthewire.org/
**username** : natas22
**password** : d8rwGBl0Xslg3b76uh3fEbSlnOUBlozz

**Previous level** : [[Natas 21 → 22 Walkthrough]]

After logging in, the main page should look like this:

![[natas22 main.png]]

So, we see nothing. We view the source code to see if we can find anything.

![[natas22 source.png]]

We understand that the site needs an array key named “revelio” to exist so the site can display the credentials.

This actually is pretty simple to do. We can directly inject `?revelio` into the `URL`. Just like so :

![[natas22 url inj.png]]

 So this is strange, we see that nothing happens in the site and nothing is displayed again.

To see if anything happened at all we can enable `FoxyProxy`  and `BurpSuite` and do the same thing, but now we will go to the `HTTP history` tab :

![[natas22 http history.png]]

Here we see 2 GET requests. This happened because the site redirects us to the `http://natas22.natas.labs.overthewire.org/`  and keeps us away from the `http://natas22.natas.labs.overthewire.org?revelio` . The one we need is the one that has `?revelio` in the URL segment. 

We click on it and we inspect the request :

![[natas22 mod req.png]]

This is the request that was generated when we injected `?revelio` in the `URL` :

![[natas22 main req.png]]

Next to it we see the response :

![[natas22 final.png]]

And there you have it. Enjoy the next level.