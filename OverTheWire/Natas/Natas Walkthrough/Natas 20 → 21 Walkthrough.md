**Level info**
**URL** : http://natas20.natas.labs.overthewire.org/
**username** : natas20
**password** : p5mCvP7GS2K6Bmt3gqhM2Fc1A5T8MVyw

**Previous level** : [[Natas 19 → 20 Walkthrough]]

After logging in, the main page should look like this:

![[natas20 main.png]]

We see the message :` You are logged in as a regular user. Login as an admin to retrieve credentials for natas21`
Let's take a look at the source code to understand what the vulnerability is exactly.

```php
<?php

function debug($msg) { /* {{{ */
	if(array_key_exists("debug", $_GET)) {
		print "DEBUG: $msg<br>";
	}
}
/* }}} */
function print_credentials() { /* {{{ */
	if($_SESSION and array_key_exists("admin", $_SESSION) and $_SESSION["admin"] == 1) {
	print "You are an admin. The credentials for the next level are:<br>";
	print "<pre>Username: natas21\n";
	print "Password: <censored></pre>";
	} else {
	print "You are logged in as a regular user. Login as an admin to retrieve credentials for natas21.";
	}
}
/* }}} */

/* we don't need this */
function myopen($path, $name) {
	//debug("MYOPEN $path $name");
	return true;
}

/* we don't need this */
function myclose() {
	//debug("MYCLOSE");
	return true;
} 

function myread($sid) {
	debug("MYREAD $sid");
	if(strspn($sid, "1234567890qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM-") != strlen($sid)) {
	debug("Invalid SID");
		return "";
	}
	$filename = session_save_path() . "/" . "mysess_" . $sid;
	if(!file_exists($filename)) {
		debug("Session file doesn't exist");
		return "";
	}
	debug("Reading from ". $filename);
	$data = file_get_contents($filename);
	$_SESSION = array();
	foreach(explode("\n", $data) as $line) {
		debug("Read [$line]");
	$parts = explode(" ", $line, 2);
	if($parts[0] != "") $_SESSION[$parts[0]] = $parts[1];
	}
	return session_encode() ?: "";
} 

function mywrite($sid, $data) {
	// $data contains the serialized version of $_SESSION
	// but our encoding is better
	debug("MYWRITE $sid $data");
	// make sure the sid is alnum only!!
	if(strspn($sid, "1234567890qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM-") != strlen($sid)) {
	debug("Invalid SID");
		return;
	}
	$filename = session_save_path() . "/" . "mysess_" . $sid;
	$data = "";
	debug("Saving in ". $filename);
	ksort($_SESSION);
	foreach($_SESSION as $key => $value) {
		debug("$key => $value");
		$data .= "$key $value\n";
	}
	file_put_contents($filename, $data);
	chmod($filename, 0600);
	return true;
}

/* we don't need this */
function mydestroy($sid) {
	//debug("MYDESTROY $sid");
	return true;
}
/* we don't need this */
function mygarbage($t) {
	//debug("MYGARBAGE $t");
	return true;
}

session_set_save_handler(
	"myopen",
	"myclose",
	"myread",
	"mywrite",
	"mydestroy",
	"mygarbage");
session_start();

if(array_key_exists("name", $_REQUEST)) {
	$_SESSION["name"] = $_REQUEST["name"];
	debug("Name set to " . $_REQUEST["name"]);
}

print_credentials();

$name = "";
if(array_key_exists("name", $_SESSION)) {
	$name = $_SESSION["name"];
}

?>
```

After reading the code we understand that at first it Implements a custom session storage using flat files named `mysess_<session_id>` .  Then it uses a simple key-value format for session storage instead of PHP's native serialized session format and only users with `$_SESSION["admin"] == 1` are shown the credentials for the next level. There is no sanitization of `$value`, so if an attacker sets a session variable (like name) to contain a newline character `\n`, it breaks the expected structure of the file.

The technique we are going to use is called [session fixation](https://owasp.org/www-community/attacks/Session_fixation) and it basically means that we are going to manipulate the way session IDs are generated and make the website show us the credentials without us actually being an admin.

So to do that we are going to fire up `Burp Suite` and `FoxyProxy` (our two best friends), write something random in the input box in the natas website and capture the request. 

The request should look something like this :

![[natas20 req.png]]

Then we right click and we send it to the repeater :

![[natas20 repeater send.png]]

In the repeater we can firstly add `?debug` in the end of the `Referer` header :

![[natas20 referer debug.png]]

Then we can break the normal code structure by adding `%0A` which in `URL encoding` makes it a character for `new line (\n)` because there is no `input sanitization`. After that we write `admin` and for it to be `true` we should add a `space` which is `%20` in `URL encoding` is and then write `1` which is just `1`.

After our modifications the request looks like this :

![[natas20 mod req.png]]

We hit Send and the response page refreshes and shows us this :

![[natas20 repeater resp.png]]


> [!NOTE] Note
> Sometimes the response page doesn't work properly if you don't get the following results hit Send the request again a couple times and you should be able to get the credentials.


To confirm if this method works on the site too we can do the exact same thing we did in the Repeater to the Proxy capture.

So we capture the request then add `?debug` at the end of the `Referer` and change the name value to `something%0Aadmin%201`
then we press `Forward`. The following page should look like this :

![[natas20 final.png]]


> [!NOTE] Note
> Again if the site doesn't give you the response with the credential in the first try, intercept another request and try again.
> We've had trouble on first trying this specific level but this was the best solution without writing any external scripts. 

And there you have it. Enjoy the next level.