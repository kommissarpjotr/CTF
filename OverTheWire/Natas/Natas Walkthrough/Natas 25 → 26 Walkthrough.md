**Level info**
**URL** : http://natas25.natas.labs.overthewire.org/
**username** : natas25
**password** : ckELKUWZUfpOv6uxS6M7lXBpBssJZ4Ws

**Previous level** : [[Natas 24 → 25 Walkthrough]]

After logging in, the main page should look like this:

![[natas25 main.png]]

Nothing looks too suspicious the only thing we can tamper with is the language selector, so we take a look at the source code:

```php
<?php
// cheers and <3 to malvina
// - morla

function setLanguage(){
	/* language setup */
	if(array_key_exists("lang",$_REQUEST))
		if(safeinclude("language/" . $_REQUEST["lang"] ))
			return 1;
	safeinclude("language/en");
}

function safeinclude($filename){
	// check for directory traversal
	if(strstr($filename,"../")){
		logRequest("Directory traversal attempt! fixing request.");
		$filename=str_replace("../","",$filename);
	}
	// dont let ppl steal our passwords
	if(strstr($filename,"natas_webpass")){
		logRequest("Illegal file access detected! Aborting!");
		exit(-1);
	}
	// add more checks...
	if (file_exists($filename)) {
		include($filename);
		return 1;
	}
	return 0;
}

function listFiles($path){
	$listoffiles=array();
	if ($handle = opendir($path))
		while (false !== ($file = readdir($handle)))
			if ($file != "." && $file != "..")
				$listoffiles[]=$file;
	closedir($handle);
	return $listoffiles;
}

function logRequest($message){
	$log="[". date("d.m.Y H::i:s",time()) ."]";
	$log=$log . " " . $_SERVER['HTTP_USER_AGENT'];
	$log=$log . " \"" . $message ."\"\n";
	$fd=fopen("/var/www/natas/natas25/logs/natas25_" . session_id() .".log","a");
	fwrite($fd,$log);
	fclose($fd);
}
?>

<?php

foreach(listFiles("language/") as $f)
echo "<option>$f</option>";

?>

<?php

session_start();
setLanguage();

echo "<h2>$__GREETING</h2>";
echo "<p align=\"justify\">$__MSG";
echo "<div align=\"right\"><h6>$__FOOTER</h6><div>";

?>
```

From the source code we understand 3 things:

1) That the `safeinclude()` function contains the language parameter so it sanitizes the request parameter regarding directory traversal and blocks us from accessing files which name has `natas_webpass` in their name.

2) That the code replaces all `../` with an empty string which can be easily bypassed with `....//`.

3)   That the `logRequest` method, which is meant to record user session events like violations in the `safeinclude()` function attaches the `logRequest` to the file named `natas25_<PHPSESSID>.log` in the logs. The current date and time, the [HTTP_USER_AGENT](https://en.wikipedia.org/wiki/User-Agent_header), and the message are included. We can enter anything we want here because, as we know, the `HTTP_USER_AGENT` is a `client-controlled` value.

So we can start by capturing the request with `BurpSuite` and `FoxyProxy` so we can modify it.

The initial request should look something like this :

![[natas25 init req.png]]

So as we said we can freely modify the `User-Agent` value and we can make it echo the contents of the password file, by inserting the following as a value :

```php
<?php echo 'natas26: ' . file_get_contents('/etc/natas_webpass/natas26'); ?>
```

After our modification :

![[natas25 usr agent.png]]

After that we can focus on traversing to the directory that the password is stored.

Start by copying the `PHPSESSID` cookie value. Then at the top of the request next to `?lang `we delete the whats after the `=` and we insert the `path` to the log file which stores the the events from the `"violations"` we make. So we insert the path which is `../logs/natas25_<PHPSESSID>.log` but as we saw in the source code the `../` is sanitized to bypass that we can insert `....//` because the middle two dots and slash will be sanitized but the rest `../` will lead us to the log path. 

So the finished path should look like this :

![[natas25 get.png]]

So the finished request should look something like this :

![[natas25 mod req.png]]

So we hit `Forward` and we go back to our browser to look at the results :

![[natas25 final.png]]

And there you have it, enjoy the next level.