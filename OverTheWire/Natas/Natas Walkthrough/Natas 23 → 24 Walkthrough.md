**Level info**
**URL** : http://natas23.natas.labs.overthewire.org/
**username** : natas23
**password** : dIUQcI3uSus1JEOSSWRAEXBG8KbR8tRs

**Previous level** : [[Natas 22 → 23 Walkthrough]]

After logging in, the main page should look like this:

![[natas23 main.png]]

There is no immediate give away so we look in the source code for any hints :

```php
<?php

if(array_key_exists("passwd",$_REQUEST)){
	if(strstr($_REQUEST["passwd"],"iloveyou") && ($_REQUEST["passwd"] > 10 )){
		echo "<br>The credentials for the next level are:<br>";
		echo "<pre>Username: natas24 Password: <censored></pre>";
	}
	else{
		echo "<br>Wrong!<br>";
	}
}
// morla / 10111
?>
```
  
We understand that the code checks is there is a `passwd` key in the request. Then the [strstr()](https://www.php.net/manual/en/function.strstr.php)
checks id the `passwd` string contains `iloveyou` as a [substring](https://en.wikipedia.org/wiki/Substring) and finally if the `passwd` is bigger than 10. 

This is actually pretty basic to solve, and the exploit is called [PHP type juggling](https://www.php.net/manual/en/language.types.type-juggling.php) and is logic errors created in the code when calculating something. 

We can start by typing any number bigger than 10 in the password box and follow it up with `iloveyou`.  From `11iloveyou` onward everything should work.

So we decided to use `11iloveyou` :

![[natas23 input.png]]

After pressing login :

![[natas23 final.png]]

And there you have it. Enjoy the next level.