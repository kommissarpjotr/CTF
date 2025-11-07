**Level info**
**URL** : http://natas5.natas.labs.overthewire.org/
**username** : natas5
**password** : 0n35PkggAPm2zbEpOU802c0x0Msn1ToK

**Previous level** : [[Natas 4 → 5 Walkthrough]]

After logging in, the main page should look like this:

![[natas5 main.png]]

So we see that we are not logged in. So let's view the source code :

![[natas5 source.png]]

After trying to view the source code we see that its blanc and it it only says : `Access disallowed. You are not logged in 

Once again we right click but instead of pressing view page source we can select inspect and then go to the storage section of the site and then select cookies.

There we find the culprit :

![[natas5 cookie tab.png]]

A cookie named `loggedin` with a value of `0`. We can change the value from a `0` to a `1`. That makes the cookie from a `false` to a `true` and after hitting reload on the page we get the following :

![[natas5 final.png]]

And there you have it. Enjoy the next level.