**Level info**
**URL** : http://natas24.natas.labs.overthewire.org/
**username** : natas24
**password** : MeuqmfJ8DDKuTr5pcvzFKSwlxedZYEWd

**Previous level** : [[Natas 23 → 24 Walkthrough]]

After logging in, the main page should look like this:

![[natas24 main.png]]

The main page looks identical to the previous level. We check the source code to see if we find anything more interesting. 

```php
<?php

if(array_key_exists("passwd",$_REQUEST)){
	if(!strcmp($_REQUEST["passwd"],"<censored>")){
		echo "<br>The credentials for the next level are:<br>";
		echo "<pre>Username: natas25 Password: <censored></pre>";
	}
	else{
		echo "<br>Wrong!<br>";
		}
	}    
	// morla / 10111   
?>
```

By reading the code we understand that there is a [strcmp](https://www.php.net/manual/en/function.strcmp.php) function that compares the two strings together and returns a value of 0 if the strings are equal, a value less than 0 if the first string is smaller than the second, and a value grater than 0 if the second string is greater than the first one.

To bypass the comparison we can first enter a random input to the Password box and then modify the `URL` to make the website think the first string (our input) is an array.

The website should look like this after our first random input:

 ![[natas24 rng input.png]]

We modify the `URL` to ignore the `strcmp`, to do than we insert `[]` in the URL  after the `?passwd` and before the `=something`.

![[natas24 url.png]]

The end result should look like this:

![[natas24 final.png]]

And there you have it, enjoy the next level.