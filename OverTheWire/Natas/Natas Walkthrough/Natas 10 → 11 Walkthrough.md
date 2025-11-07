**Level info**
**URL** : http://natas10.natas.labs.overthewire.org/
**username** : natas10
**password** : t7I5VHvpa14sJTUGV0cbEsbYfFP2dmOu

**Previous level** : [[Natas 9 → 10 Walkthrough]]

After logging in, the main page should look like this:

![[natas10 main.png]]

We now see that the page now filters certain characters and if we see the source code :

```php
<?php

$key = "";
if(array_key_exists("needle", $_REQUEST)) {
	$key = $_REQUEST["needle"];
}

if($key != "") {
	if(preg_match('/[;|&]/',$key)) {
		print "Input contains an illegal character!";
	} else {
	passthru("grep -i $key dictionary.txt");
	}
}

?>
```

They have indeed started filtering the characters `/[;|&]/` with the use of the [preg_match()](https://www.php.net/manual/en/function.preg-match.php) function which searches the string for pattern, and returns true if the pattern exists otherwise returns false. 

We see that the key exists in the `dictionary.txt` and that there is a [passthu](https://www.php.net/manual/en/function.passthru.php) function. This is a function that executes an external shell command and directly outputs the result to the browser. 

To solve the level we can use a method like [command injection](https://owasp.org/www-community/attacks/Command_Injection) to display the output we want. So we use `$` followed by the command we want in the input box because `$` is not filtered. 

The command we will be using is :

```
$(cat cat /etc/natas_webpass/natas11
```

After writing the command and hitting enter the site refreshes and we get the following page :

![[natas10 final.png]]

And there you have it. Enjoy the next level.