**Level info**
**URL** : http://natas12.natas.labs.overthewire.org/
**username** : natas12
**password** : yZdkjAYZRd3R7tq7T5kXMjMJlOIkzDeB

**Previous level** : [[Natas 11 → 12 Walkthrough]]

After logging in, the main page should look like this:

![[natas12 main.png]]

This level looks like it has `Unrestricted File Upload Vulnerability with No Security Checks`. To confirm that we first look in the source code :

```php
<?php

function genRandomString() {
	$length = 10;
	$characters = "0123456789abcdefghijklmnopqrstuvwxyz";
	$string = "";
	
	for ($p = 0; $p < $length; $p++) {
		$string .= $characters[mt_rand(0, strlen($characters)-1)];
	}
	
	return $string;
}

function makeRandomPath($dir, $ext) {
	do {
	$path = $dir."/".genRandomString().".".$ext;
	} while(file_exists($path));
	return $path;
}  

function makeRandomPathFromFilename($dir, $fn) {
	$ext = pathinfo($fn, PATHINFO_EXTENSION);
	return makeRandomPath($dir, $ext);
}

if(array_key_exists("filename", $_POST)) {
	$target_path = makeRandomPathFromFilename("upload", $_POST["filename"]);
		if(filesize($_FILES['uploadedfile']['tmp_name']) > 1000) {
		echo "File is too big";
	} else {
		if(move_uploaded_file($_FILES['uploadedfile']['tmp_name'], $target_path)) {
		echo "The file <a href=\"$target_path\">$target_path</a> has been uploaded";
	} else{
		echo "There was an error uploading the file, please try again!";
		}
	}

} else {

?>

<?php print genRandomString(); ?>

<?php } ?>
```

The code starts with the `genRandomString()` function that generates a random 10 character long string containing both lowercase characters and numbers.

Then the `makeRandomPath()` function takes a directory and a file extension and creates a random, non-existing file path and keeps generating a random filename using `genRandomString()` and the given extension until it finds one that doesn’t already exist in the directory, then it returns a file path like `upload/nr38nfe97g.png`. 

After that the `makeRandomPathFromFilename()` function extracts the file extension from `$fn` using `pathinfo()` then it calls `makeRandomPath()` to get a safe, non-colliding random path with the same extension.

The file uploading works by checking if `filename`exists in the `POST` array. Then the `makeRandomPathFromFilename()` function is used to make a random path that doesn't exist. Then it checks the file size and if its bigger than 1000 bytes its rejected. If the file is smaller than 1000 bytes it gets moved to the secret path and it echoes a clickable link else it displays and error.

To start solving this level we need to make a `webshell` because the site has a `Remote Code Execution (RCE)` vulnerability what can allow anyone to to run arbitrary code on a remote machine, connecting to it over any network. 

The `webshell` we will be using is :

```php
<?php echo shell_exec($_GET['e'].' 2>&1'); ?>
```

The `$_GET['e']` takes input directly from the URL query string (like ?e=ls).
The `shell_exec()` executes that input as a system command on the server.
The ' 2>&1' redirects error output to standard output to see what's going on.
And echo just displays the command result.

So we proceed and make a `.php` file you can name it however you like i doesn't matter. mine will be natas12.php :

![[natas12 php file.png]]

After that we can go back to the natas page and press the `Browse` button and select the file we just saved but don't press the `Upload File` button yet. First we need to open the inspect page. To do that we can press the `F12` key or right click and press inspect. 

There open the cascades and locate the `body` with a nested `div` and inside there is a `form` cascade. We need to change the extension of our file to `.php` because the code makes all selected files to `.jpg` before they get uploaded :

![[natas12 inspect value initial.png]]

When we change it it should look like this :

![[natas12 inspect value after.png]]

Then we press upload file the page refreshes and now there is a clickable link displayed :

![[natas12 clickable link.png]]

Now we click it and we get redirected to the following site :

![[natas12 link page.png]]

Now we can execute any command we like be we need to insert `?e=` after the URL. The first thing we try is `ls`, to see if everything works :

![[natas12 RCE ls.png]]

We see a bunch of files but our flag is nowhere to be seen. The next thing we try is to cat the password file just like level 10, with the direct path which is `/etc/natas_webpass/natasX` where `X` is the number of the target level. Also to write a space we need to write `%20` which is the space encoded in URL encoding. 

So the final `URL` should look like this :

![[natas12 final url.png]]

 After hitting enter the site refreshes and we get the following page :

![[natas12 final.png]]

And there you have it. Enjoy the next level.