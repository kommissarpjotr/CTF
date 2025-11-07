**Level info**
**URL** : http://natas11.natas.labs.overthewire.org/
**username** : natas11
**password** : UJdqkK1pTu6VLt9UHWAgRZz6sVUZ3lEk

**Previous level** : [[Natas 10 → 11 Walkthrough]]

After logging in, the main page should look like this:

![[nata11 main.png]]

In this level there is `Insecure XOR Encryption "protected" cookies`, what an irony. Let’s view source code.

```php
<?php

$defaultdata = array( "showpassword"=>"no", "bgcolor"=>"#ffffff"); 

function xor_encrypt($in) {
	$key = '<censored>';
	$text = $in;
	$outText = '';
	
	// Iterate through each character
	for($i=0;$i<strlen($text);$i++) {
	$outText .= $text[$i] ^ $key[$i % strlen($key)];
	}
	
	return $outText;
	
}

function loadData($def) {
	global $_COOKIE;
	$mydata = $def;
	if(array_key_exists("data", $_COOKIE)) {
	$tempdata = json_decode(xor_encrypt(base64_decode($_COOKIE["data"])), true);
	if(is_array($tempdata) && array_key_exists("showpassword", $tempdata) && array_key_exists("bgcolor", $tempdata)) {
	if (preg_match('/^#(?:[a-f\d]{6})$/i', $tempdata['bgcolor'])) {
	$mydata['showpassword'] = $tempdata['showpassword'];
	$mydata['bgcolor'] = $tempdata['bgcolor'];
		}
	}
	}
	
	return $mydata;
	
}

  

function saveData($d) {
	setcookie("data", base64_encode(xor_encrypt(json_encode($d))));
}

$data = loadData($defaultdata);

if(array_key_exists("bgcolor",$_REQUEST)) {
	if (preg_match('/^#(?:[a-f\d]{6})$/i', $_REQUEST['bgcolor'])) {
		$data['bgcolor'] = $_REQUEST['bgcolor'];
	}
}

saveData($data);

?>

<?=$data['bgcolor']?>

<?

if($data["showpassword"] == "yes") {
	print "The password for natas12 is <censored><br>";
}

?>

<?=$data['bgcolor']?>
```

The source code is hefty this time but if we read through we understand that `showpassword` and `bgcolor` are stored in the same array.

The function named `xor_encryption` is a `XOR` encryption using a censored key. 
Next the `loadData()` function takes the `cookie value`, decodes it, and then uses it to set web page values (the background color and whether we see the password or not).

Then it checks if there is a `data` array from the browser cookie, the value is `base64` decoded, then `XOR` encrypted, then `JSON` decoded.

Then the `bgcolor` is read out of the array and checked against a `hex color`. If the `showpassword` key exists, it is also copied over to the `$mydata` value.

Next the `saveData()` function, which encodes and encrypts the data array and saves it as a cookie in the user’s browser. 

Then the `array_key_exist()` function gets the `bgcolor`.

At last the `saveData()` function is called with the default values.

We understand that we need to find the `XOR key` to be able to change the value of `showpassword` from no to yes.

We can do that by decoding `from base64` to `XOR` (because XOR uses the same procedure for both encoding and decoding) but we need a compiled string of the `defaultdata` array value. We can do that with a PHP compiler either an online one or a local one, we will get the same results either way.

We'll be using [OneCompiler.com/php](https://onecompiler.com/php) because it's ease of use :

![[natas11 onecompiler.png]]

We need to modify the code to display the original array before the `XOR` encryption.
So we make the following changes :

![[natas11 compiler code.png]]

My output is :

![[natas11 compiler output.png]]

```
eyJzaG93cGFzc3dvcmQiOiJubyIsImJnY29sb3IiOiIjZmZmZmZmIn0=
```

Then we need to go to the cookie tab/storage in the dev tools and copy the value of the cookie .

![[natas11 initial cookie.png]]
```
HmYkBwozJw4WNyAAFyB1VUcqOE1JZjUIBis7ABdmbU1GIjEJAyIxTRg%3D
```

The the next thing we need to do is to open [CyberChef](https://gchq.github.io/CyberChef/) in our browser :

![[natas11 cyberchef.png]]

Now we drag and drop the  `from base64` and `XOR` operations in the recipe section. We paste our cookie value to the input , and the compiled string in the `XOR key` box, We also need to change the `Hex` option `to Base64`. The output we get should be the `XOR key` looped :

![[natas11 key recipe.png]]

So my XOR key is `eDWo`. Now we can change the value of the `showpassword` parameter in the `$defaultdata` array form a no to a yes in the input section. While using the `XOR key` in the key box also we need to remove the `from base64` and add `to base64` after it and make the key `UTF8`. 

After that the page should look like this :

![[natas11 final cookie.png]]

At last we can go back to the natas page and paste the last output to the site's cookie just like so :

![[natas11 last cookie.png]]

 After hitting enter the site refreshes and we get the following page :

![[natas11 final.png]]

And there you have it. Enjoy the next level.