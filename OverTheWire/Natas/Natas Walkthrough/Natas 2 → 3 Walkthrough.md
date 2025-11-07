**Level info**
**URL** : http://natas2.natas.labs.overthewire.org/
**username** : natas2
**password** : TguMNxKo1DSa1tujBLuZJnDUlCcUAPlI

**Previous level** : [[Natas 1 → 2 Walkthrough]]

After logging in, the main page should look like this:

![[natas2 main.png]]

We see that the page doesn't have anything on the page, so we need to look at the source code :

![[natas2 source.png]]

We see that there is a file called `pixel.png` in the source code but we can also see that there is a [directory](https://en.wikipedia.org/wiki/Directory_(computing)) name before it, so we can add the directory path to the URL to see if anything else is in that directory. 

![[natas2 url.png]]

After we insert the path to the directory in the URL we get the following site:

![[natas2 path.png]]
We can see a `.txt` file named users and we can interact with it. So after clicking it we get the following site:

![[natas2 final.png]]

And there you have it. Enjoy the next level.