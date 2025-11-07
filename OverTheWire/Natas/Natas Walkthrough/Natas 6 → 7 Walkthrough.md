**Level info**
**URL** : http://natas6.natas.labs.overthewire.org/
**username** : natas6
**password** : 0RoJwHdSKWFTYR5WuiAewauSuNaBXned

**Previous level** : [[Natas 5 → 6 Walkthrough]]

After logging in, the main page should look like this:

![[natas6 main.png]]

We open up the source page and we see there is an [include](https://www.php.net/manual/en/function.include.php) expression in the PHP source code :

```php
<?php

include "includes/secret.inc";
	if(array_key_exists("submit", $_POST)) { 
		if($secret == $_POST['secret']) { 
		print "Access granted. The password for natas7 is <censored>";
		
		} else { 
		print "Wrong secret";
		}
	}
	
?>`
```

The `include` statement takes all the text/code/markup that exists in the specified file and copies it into the file that uses the `include` statement. The other part of the code is simply a displayed message when an input is submitted. So we can use the included path in the `URL` to see what that file contains.

The modified URL :

![[natas6 url.png]]

After pressing enter we get a the following :

![[natas6 secret.png]]

We copy the text inside the apostrophes and we paste it in the input box in the main site just like so :

![[natas6 input.png]]

After hitting enter we get an updated page :

![[natas6 final.png]]

And there you have it. Enjoy the next level.