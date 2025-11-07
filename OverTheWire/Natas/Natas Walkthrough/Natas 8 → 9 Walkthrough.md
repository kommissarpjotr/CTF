**Level info**
**URL** : http://natas8.natas.labs.overthewire.org/
**username** : natas8
**password** : xcoXLmzMkoIP9D7hlgPlh9XD7OgLAe5Q

**Previous level** : [[Natas 7 → 8 Walkthrough]]

After logging in, the main page should look like this:

![[natas8 main.png]]

There is no immediate give away so we better look in the source code for any hints :

```php
<?php

$encodedSecret = "3d3d516343746d4d6d6c315669563362";

function encodeSecret($secret) {
    return bin2hex(strrev(base64_encode($secret)));
}

if(array_key_exists("submit", $_POST)) {
    if(encodeSecret($_POST['secret']) == $encodedSecret) {
    print "Access granted. The password for natas9 is <censored>";
    } else {
    print "Wrong secret";
    }
}

?>
```

So we see an `encoded string` of numbers and letters. 
After that there is a function that encodes the string to [base64](https://en.wikipedia.org/wiki/Base64) then the [strrev](https://www.php.net/manual/en/function.strrev.php) reverses the string and then it converts the reversed string into its [hexadecimal](https://en.wikipedia.org/wiki/Hexadecimal).

We can use a tool like [CyberChef](https://gchq.github.io/CyberChef/) to decode the string. 


![[natas8 cyberchef.png]]


So we need to to start `from hexadecimal` then `reverse` the string and after that `from base64`.
We insert the the `encodedSecret` value to the input and we drag and drop the needed operations to the recipe section then we click bake at the bottom.

The finished result should look something like this :

![[natas8 cyberchef recipe.png]]

We can now copy the output and paste it to the the input box in the natas page just like so :

![[natas8 input.png]]

After hitting enter the site refreshes and we get the following page :

![[natas8 final.png]]

And there you have it. Enjoy the next level.