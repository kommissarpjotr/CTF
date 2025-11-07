**Level info**
**URL** : http://natas9.natas.labs.overthewire.org/
**username** : natas9
**password** : ZE1ck82lmdGIoErlhQgWND6j2Wzz6b6t

**Previous level** : [[Natas 8 → 9 Walkthrough]]

After logging in, the main page should look like this:

![[natas9 main.png]]

No immediate give away so we'll be checking the source code :

```php
<?php

$key = "";
if(array_key_exists("needle", $_REQUEST)) {
	$key = $_REQUEST["needle"];
}

if($key != ""){
	passthru("grep -i $key dictionary.txt");
}

?>
```

We see that the key exists in the `dictionary.txt` and that there is a [passthu](https://www.php.net/manual/en/function.passthru.php) function. This is a function that executes an `external shell command` and directly outputs the result to the browser. So we can use `;` to differentiate commands just like `pipes` in the Linux terminal.

We start by using [; ls](https://man7.org/linux/man-pages/man1/ls.1.html) and we will go on from there :
   
![[natas9 input try.png]]

After hitting enter the site refreshes and we get the following page with the contents of the `dictionary.txt` :

![[natas9 dictionary.png]]

We can try [; pwd](https://man7.org/linux/man-pages/man1/pwd.1.html) to see in which directory we are :

![[natas9 path.png]]

So now we know we are in `/var/www/natas/natas9 directory`. We can try `; cd -- ; pwd` to see if it takes us to the home directory but there is no output. 

[cd](https://man7.org/linux/man-pages/man1/cd.1p.html) 
[pwd](https://man7.org/linux/man-pages/man1/pwd.1.html)

> [!NOTE]
> 
> Then next thing we can try is to directly read the file the natas password is located. From the introduction page in the natas wargame we know the passwords are located in the the /etc/natas_webpass/ E.g. the password for natas5 is stored in the file /etc/natas_webpass/natas5 and only readable by natas4 and natas5.

![[natas9 reminder.png]]


Having that in mind we can try to see if the file exists by using :

```
; ls /etc/natas_webpass/natas10
```

The resulting page :

![[natas9 check.png]]

The file does exist so we can read it with the [cat](https://man7.org/linux/man-pages/man1/cat.1.html) command by writing :

```
;cat /etc/natas_webpass/natas10
```

The resulting page :

![[natas9 final.png]]

And there you have it. Enjoy the next level.