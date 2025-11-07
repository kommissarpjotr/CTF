**Level info**
**URL** : http://natas3.natas.labs.overthewire.org/
**username** : natas3
**password** : 3gqisGdR0pjm6tpkDKdIWO2hSvchLeYH

**Previous level** : [[Natas 2 → 3 Walkthrough]]

After logging in, the main page should look like this:

![[natas3 main.png]]


We see that the page doesn't have anything on the page, so we need to look at the source code :

![[natas3 source.png]]
This is hinting the existence of a [robots.txt](https://en.wikipedia.org/wiki/Robots.txt) file. A `robots.txt` file tells search engine crawlers which URLs the [crawler](https://en.wikipedia.org/wiki/Web_crawler) can access on your site. This is used mainly to avoid overloading your site with requests. it is NOT a mechanism for keeping a web page out of Google. Users can also browse the `robots.txt` file directly in the URL.

So we input `/robots.txt` in the end of the URL :

![[natas3 robots url.png]]

After we hit enter the page should look something like this :

![[natas3 robots main.png]]

We see a directory name called `/s3cr3t/` . We can safely assume that there lies a file with the password to the following level. 

So we write `/s3cr3t/` at the of the URL : 

![[natas3 secret url.png]]

The page will refresh and it will look something like this :

![[natas3 secret main.png]]

There we see and `users.txt` just like the previous level and after clicking it we get redirected in the following site that will look something like this :

![[natas3 final.png]]

And there you have it. Enjoy the next level.