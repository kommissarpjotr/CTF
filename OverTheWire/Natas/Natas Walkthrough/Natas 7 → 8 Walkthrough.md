**Level info**
**URL** : http://natas7.natas.labs.overthewire.org/
**username** : natas7
**password** : bmg8SvU1LizuWjx3y7xkNERkHxGre0GS

**Previous level** : [[Natas 6 → 7 Walkthrough]]

After logging in, the main page should look like this:

![[natas7 main.png]]

After clicking the home and about page we don't see anything standing out. So we go to the source code :

![[natas7 source.png]]

When in either the home page or the about page we can modify the `URL` to change the value of page to the one in the source code hint :

From :
![[natas7 home url.png]]
To :
![[natas7 modified url.png]]

After hitting enter the page refreshes and we get the following page :

![[natas7 final.png]]

And there you have it. Enjoy the next level.