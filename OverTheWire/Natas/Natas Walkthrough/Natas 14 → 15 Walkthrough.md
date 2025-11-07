**Level info**
**URL** : http://natas14.natas.labs.overthewire.org/
**username** : natas14
**password** : z3UYcr4v4uBpeX8f7EZbMHlzK4UR2XtQ

**Previous level** : [[Natas 13 → 14 Walkthrough]]

After logging in, the main page should look like this:

![[natas14 main.png]]

We see a username and a password input boxes. To understand the vulnerability we first need to look at the source code :

```php
<?php

if(array_key_exists("username", $_REQUEST)) {
	$link = mysqli_connect('localhost', 'natas14', '<censored>');
	mysqli_select_db($link, 'natas14');	
	
	$query = "SELECT * from users where username=\"".$_REQUEST["username"]."\" and password=\"".$_REQUEST["password"]."\"";
	if(array_key_exists("debug", $_GET)) {
		echo "Executing query: $query<br>";
	}
	
	if(mysqli_num_rows(mysqli_query($link, $query)) > 0) {
		echo "Successful login! The password for natas15 is <censored><br>";
	} else {
		echo "Access denied!<br>";
		
	}
	mysqli_close($link);
} else {

?>

<?php } ?>
```

Firstly the code looks if the `username` exists in the `$_REQUEST`. 
Then it connects to a `MySQL database` in localhost, with the the credentials`username : natas14` and the password is censored. 
It establishes the connection with the database with `mysqli_connect()`. 
Then it selects the database with `mysqli_select_db`. 
After that the script builds an `SQL query` by directly putting user input in series. 
Then if `?debug` exists in the `URL` it prints the `query`. 
After that it executes the query with `mysqli_query`  and it checks if the login is successful by matching any rows match the credentials using `mysqli_num_rows()`.
The `mysqli_close($link)` is used to close the connection with the database to free up resources.
Then there is an `else` that's empty. It does nothing when the username is empty.

So we see that we can skip the line confirmation we can let the username area empty because of the empty `else{}` at the bottom of the code. After reading the code more carefully we can see that the code directly feeds user input to the `SQL query`. We can use the [SQL injection](https://www.w3schools.com/sql/sql_injection.asp) method directly in the password box. After searching the web and reading about `SQL injection` we get that one of the most simple injections we find is :

```sql
" OR "1"="1 
```

So the inputs should look like this :

![[natas14 input.png]]

 After clicking login the site refreshes and we get the following page :

![[natas14 final.png]]

And there you have it. Enjoy the next level.