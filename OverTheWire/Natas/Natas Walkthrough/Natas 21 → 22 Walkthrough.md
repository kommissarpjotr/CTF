**Level info**
**URL** : http://natas21.natas.labs.overthewire.org/
**username** : natas21
**password** : BPhv63cKE1lkQl04cE5CuFTzXe15NfiH

**Previous level** : [[Natas 20 → 21 Walkthrough]]

After logging in, the main page should look like this:

![[natas21 main.png]]

Before we click on the other site's link we open up the source code for this site :

```php
<?php

function print_credentials() { /* {{{ */
	if($_SESSION and array_key_exists("admin", $_SESSION) and $_SESSION["admin"] == 1) {
	print "You are an admin. The credentials for the next level are:<br>";
	print "<pre>Username: natas22\n";
	print "Password: <censored></pre>";
	} else {
	print "You are logged in as a regular user. Login as an admin to retrieve credentials for natas22.";
	}
}
/* }}} */

session_start();
print_credentials();

?>
```

Se  we understand that this part of the code only prints the credentials. `$_SESSION` checks if the session array exists and is not a null or false,` array_key_exists("admin", $_SESSION)` checks if if "admin" exists in the `$_SESSION `array and finally ` $_SESSION["admin"] == 1` checks if the value of admin is 1. 

Now hopping into the other site's main page :

![[natas21 exp main.png]]

We don't see anything suspicious from the get go we we again open up the source code :

```php
<?php

session_start();

// if update was submitted, store it
if(array_key_exists("submit", $_REQUEST)) {
	foreach($_REQUEST as $key => $val) {
	$_SESSION[$key] = $val;
	}
}

if(array_key_exists("debug", $_GET)) {
	print "[DEBUG] Session contents:<br>";
	print_r($_SESSION);
}

// only allow these keys
$validkeys = array("align" => "center", "fontsize" => "100%", "bgcolor" => "yellow");
$form = "";

$form .= '<form action="index.php" method="POST">';
foreach($validkeys as $key => $defval) {
	$val = $defval;
	if(array_key_exists($key, $_SESSION)) {
	$val = $_SESSION[$key];
	} else {
	$_SESSION[$key] = $val;
	}
$form .= "$key: <input name='$key' value='$val' /><br>";
}
$form .= '<input type="submit" name="submit" value="Update" />';
$form .= '</form>';

$style = "background-color: ".$_SESSION["bgcolor"]."; text-align: ".$_SESSION["align"]."; font-size: ".$_SESSION["fontsize"].";";
$example = "<div style='$style'>Hello world!</div>";

?>
```

So we have a form to customize `align`, `fonstsize` and `bgcolor` which applies values to a `div` with inline styles. Also we have the user-submitted setting via `$_REQUEST` and stores them to the session. We don't see any sanitization so we can include a modified `$_GET`, `$_POST` or `$_COOKIE` because they are stored in the session. So we can input `admin` key and give it the value of `1`. 

This vulnerability is called [XSS(Cross Side Scripting)](https://owasp.org/www-community/attacks/xss/). These attacks involve injecting harmful scripts into websites that are otherwise safe and trusted.

Now we fire up Burp Suite and FoxyProxy and we capture both sites' requests.

Main page request :

![[natas21 main req.png]]

Experimenter site's request :

![[natas21 exp req.png]]

First thing we can do is to add `?debug` in the end of the` Referer` in the experimenter site. After that at the line which has the `align`, `fintsize` and `bgcolor` we can add `&admin=1` which causes the main site session to have the `admin key` with the value of 1 in it causing it to print the credentials. But before Forwarding any request we should copy the Cookie Value of the Experimenter site and paste it to the Cookie value of the main site. 

The finished Request of the main site should look like this :

![[natas21 main mod req.png]]

The finished Request of the experimenter site should look like this :

![[natas21 exp mod req.png]]

Now we Forward the experimenter site's request and immediately after that the main site's request.

Now we can go back to our browser and look our results. We see that the experimenter site has 0 changes. The main page should look something like this :

![[natas final.png]]

And there you have it. Enjoy the next level.