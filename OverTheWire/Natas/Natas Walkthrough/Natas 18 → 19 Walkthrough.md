**Level info**
**URL** :  http://natas18.natas.labs.overthewire.org/
**username** : natas18
**password** : 6OG1PbKdVjyBlpxgD4DDbRG6ZLlCGgCJ

**Previous level** : [[Natas 17 → 18 Walkthrough]]

After logging in, the main page should look like this:
![[natas18 main.png]]

So we see that we should be logged in as admin to retrieve the credential for the next level. To confirm that we check the source code. 

```php
<?php

$maxid = 640; // 640 should be enough for everyone

function isValidAdminLogin() { /* {{{ */
	if($_REQUEST["username"] == "admin") {
	/* This method of authentication appears to be unsafe and has been disabled for now. */
		//return 1;
	}
	return 0;
}
/* }}} */
function isValidID($id) { /* {{{ */
	return is_numeric($id);
}
/* }}} */
function createID($user) { /* {{{ */
	global $maxid;
	return rand(1, $maxid);
}
/* }}} */
function debug($msg) { /* {{{ */
	if(array_key_exists("debug", $_GET)) {
		print "DEBUG: $msg<br>";
	}
}
/* }}} */
function my_session_start() { /* {{{ */
	if(array_key_exists("PHPSESSID", $_COOKIE) and isValidID($_COOKIE["PHPSESSID"])) {
	if(!session_start()) {
		debug("Session start failed");
		return false;
	} else {
		debug("Session start ok");
		if(!array_key_exists("admin", $_SESSION)) {
		debug("Session was old: admin flag set");
		$_SESSION["admin"] = 0; // backwards compatible, secure
		}
		return true;
	}
	}
	return false;
}
/* }}} */
function print_credentials() { /* {{{ */
	if($_SESSION and array_key_exists("admin", $_SESSION) and $_SESSION["admin"] == 1) {
	print "You are an admin. The credentials for the next level are:<br>";
	print "<pre>Username: natas19\n";
	print "Password: <censored></pre>";
	} else {
	print "You are logged in as a regular user. Login as an admin to retrieve credentials for natas19.";
	}
}
/* }}} */
$showform = true;
if(my_session_start()) {
	print_credentials();
	$showform = false;
} else {
	if(array_key_exists("username", $_REQUEST) && array_key_exists("password", $_REQUEST)) {
	session_id(createID($_REQUEST["username"]));
	session_start();
	$_SESSION["admin"] = isValidAdminLogin();
	debug("New session started");
	$showform = false;
	print_credentials();
	}
}

if($showform) {

?>

<?php } ?>
```

So we understand that the site has a `cookie` that has a random value from 0 to 640 and one of the belongs to an admin account giving us access to the credentials for the next level. 

The credential boxes can be skipped altogether because there is no confirmation of them if the `PHPSESSID=X` is active. While `X` is the admin session ID value. 

So we fire up[ Burp Suite](https://portswigger.net/burp/communitydownload) and  [FoxyProxy](https://getfoxyproxy.org/) to capture our request and manipulate the session ID in the `request`.

The captured request should look like this but will have a different `PHPSESSID` value :

![[natas18 burp init.png]]

So we right click the request and we send it to the `Intruder`:

![[natas18 intruder send.png]]

In the intruder we choose `Sniper Attack` :

![[natas18 sniper.png]]

Then we highlight the value of the `PHPSESSID`. 

Highlighted :

![[natas18 intruder id.png]]

Then right click on the highlight and choose `Add Payload Possition` :

![[natas18 payload position.png]]

With payload positions added :

![[natas18 payload ins.png]]

Then on the right of the burp interface we go to the payloads section and set `Payload Type` to `Numbers`:

![[natas18 intruder num.png]]

Then in `Number Range` we set the `Type` to `Sequential` , the `From` set to 0 and the `To` set to 640 and the `Step` set to 1.

![[natas18 intruder all.png]]

Then we hit the `Start Attack` button and go grab a coffee because its going to take a while to finish.

So we let the program run by its own and we know that the the response we should get has the following displayed on the page :

![[natas18 admin msg.png]]

While the failed ids have the following displayed :

![[natas18 not usr msg.png]]

So we know the attempt we are looking for has more characters than the failed one so we can sort the request we get for the sniper attack by longest length by clicking it to show an arrow pointing downwards just like so :

![[natas18 atk sort.png]]

After it finishes we should get a request with a `length` larger than the rest.

After inspecting ours we get the following ID :

![[natas18 atk id.png]]

So mine is 119 and if we go to the response and scroll down we get the credentials for the next level :

![[natas18 final 1.png]]

We can also check if the ID works in our browser too just by going to the `cookies` tab and changing the value of the `PHPSESSID` to the one we got from burp intruder and then disable the proxy and refreshing the page gives us this :

![[natas18 final 2.png]]

And there you have it. Enjoy the next level.