
**Level info**
**URL** : http://natas17.natas.labs.overthewire.org/
**username** : natas17
**password** : EqjHJbo7LFNb8vwhHb9s75hokh5TF0OC

**Previous level** : [[Natas 16 → 17 Walkthrough]]

After logging in, the main page should look like this:

![[natas17 main.png]]

Then we need to look at the source code :

```php
<?php

/*
​￼CREATE TABLE users (
  username varchar(64) DEFAULT NULL,
  password varchar(64) DEFAULT NULL
);
*/

​if(array_key_exists("username", $_REQUEST)) {
    $link = mysqli_connect('localhost', 'natas17', '<censored>');
    mysqli_select_db($link, 'natas17');
    $query = "SELECT * from users where username=\"".$_REQUEST["username"]."\"";
    ​￼if(array_key_exists("debug", $_GET)) {
        echo "Executing query: $query<br>";
    }
    $res = mysqli_query($link, $query);
    if($res) {
    ​￼if(mysqli_num_rows($res) > 0) {
        //echo "This user exists.<br>";
    ​} else {
        //echo "This user doesn't exist.<br>";
    }
    ​} else {
        //echo "Error in query.<br>";
    }
    mysqli_close($link);
} else {
?>
```

From the code above we understand that:
-  the [SQL](https://en.wikipedia.org/wiki/SQL)  [tables](https://en.wikipedia.org/wiki/Table_(database)) have two columns, one for username and one for password
-  the username parameter in the if section checks for a [POST](https://en.wikipedia.org/wiki/POST_(HTTP)) , [GET](https://www.w3schools.com/TAgs/ref_httpmethods.asp) or a [COOKIE](https://en.wikipedia.org/wiki/HTTP_cookie) request and establish a connection in the [database](https://en.wikipedia.org/wiki/Database) with the username natas17
-  also the responses for errors, user existing and not existing are commented out 

So with the above mentioned information we understand that the method we are dealing here is **Blind SQL injection**. 

There are two ways of solving this CTF:
- The traditional injection way (boring)
- The automated way (cool shit bro)

So i decided to go the more modern way by using [sqlmap](https://sqlmap.org/), a tool for automated `SQL injection`. 

So just like in [[Natas 15 → 16 Walkthrough]] write **sqlmap -hh** in the terminal to get the manual of sqlmap.

So lets brake down the flags we are going to need :
-  `-u` flag is used to specify the URL
-  `--data` flag is used to specify the data sent to the POST request
-  `--auth-type` specifies the authentication type
-  `--auth-cred` specifies the authentication credentials
-  `--level` is used to specify the level of tests to perform
-  `--risk `is used for the risk of the test to perform
-  `--dbms` is used to force back-end DBMS to provided value (ex. mysql)
-  `–technique` is used to specify the type of payloads used
-  `--time` specifies the time delay between each request
-  `-D `specifies the name of the database
-  `-T `specifies the the name of the table
-  `--dump-all` is used to dump all the data entry in the table

The finalized terminal command we will be using is :

```bash
sqlmap -u http://natas17.natas.labs.overthewire.org --data=username=natas18 --auth-type=basic --auth-cred=natas17:EqjHJbo7LFNb8vwhHb9s75hokh5TF0OC --level=5 --risk=3 --dbms=mysql --technique=T --time-sec=5 -D natas17 -T users --dump-all
```


> [!NOTE] Note
> To use this command by yourself just change the password in `--auth-cred=natas17:`

After entering the command in the terminal we should get a response like this:

![[natas17 final.png]]

And there you have it. Enjoy the next level.