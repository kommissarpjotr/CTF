**Level info**
**URL** : http://natas19.natas.labs.overthewire.org/
**username** : natas19
**password** : tnwER7PdfWkxsG4FNWUtoAZ9VyZTJqJr

**Previous level** : [[Natas 18 → 19 Walkthrough]]

After logging in, the main page should look like this:

![[natas19 main.png]]

So we see that the page has mostly the same code as the previous level, but session IDs are no longer sequential. To confirm that we right click and select view page source. 

![[natas19 source.png]]

The source code does not give us any more clues to what we can exploit, so we go to the main page and try our luck.

Because we know we should be logged in the page as admin we tried the username `admin` and the password `admin` to see if we can retrieve any more information. 

![[natas19 login attemp.png]]

After pressing login, we get the following page :

![[natas19 deadend.png]]

So just like the previous level we check the cookies of the page :

![[natas19 init cookie.png]]

We see a cookie value that cannot be brute forced because the values are not sequential. So the cookie value might be encoded from something else.

So we copy the cookie value and we will revisit a tool we used in the beginning of this walkthrough series [CyberChef](https://gchq.github.io/CyberChef/). 

We paste the copied cookie value and we start trying different decoders.

It looks like `Hexadecimal format` (hex for short) so the first one we are going to use is `From HEX`  :

![[natas19 cyberchef.png]]

We actually got something. So we can guess that the cookie value is `X` where `X` is a number from 0 to 640 just like the previous level and then` -admin` and all encoded into hex. 

We fire up burp and `FoxyProxy` and we capture the request. Then we send the request to the `Intruder`. 

The request should look something like this when we have pressed login without filling any of the boxes :

![[natas19 request.png]]

We can delete the first digits of the `PHPSESSID` and only keep the `2d61646d696e` which is `-admin` in Hex and before that we insert 3 `Payload Positions` by right clicking and selecting add payload position just like so :

![[natas19 payload add.png]]

After that the request should look like this :

![[natas19 intruder+payloads.png]]

The we change the attack type to `Cluster Bomb Attack`  :

![[natas19 intruder attack type.png]]

So the `Hex` encoding of the digits are 30 for zero, 31 for one and so on till 39 for nine. The digits are all encoded one by one for example if 458 was to be encoded it would become `343538`. We also remember that in the previous level the maximum number of IDs is `640`. Knowing that we go in the `payload section` to the right and in `Payload Position 1` we change the `Type` to numbers and set the `Range` form 30 to 36, in `Payload Position 2 and 3 `we set the `Range` from 30 to 39. By doing this we actually make brute force IDs from 0 to 699 but its not a problem because we can just pause the attack when it surpasses the 640 mark. 

So the `Payload Position 1` configuration should look like this :

![[natas19 payload 1.png]]

And `Payload Position 2 and 3` should be identical and look like this :

![[natas19 payloads 2+3.png]]

Now we press Start Attack and go grab a coffee because it is going to take a while. After it finishes or it surpasses the 640 mark and we pause it, we can sort by `Length` just like the previous level by clicking the length button twice to have an arrow pointing downwards and the request with the most characters at the top of the list just like this :

![[natas19 correct req.png]]

So the one request we got with more characters than the others is the 281 with the cookie `3238312d61646d696e`. By going to the `Response` section and scroll down we should get the credentials for the next level.

The response :

![[natas19 correct req resp.png]]

We can also try manually inputting the value we got to our browser to check if it actually works. 

So we can copy the `PHPSESSID` value of the cookie in the request tab :

![[natas19 correct id.png]]

Now open the browser page of the Natas level and right click and hit inspect. Then go to the `cookie section` and paste the value we copied the cookie named `PHPSESSID`  just like so :

![[natas19 correct cookie browser.png]]

After disabling `FoxyProxy` and refreshing the page we get this :

![[natas19 final.png]]

And there you have it. Enjoy the next level.