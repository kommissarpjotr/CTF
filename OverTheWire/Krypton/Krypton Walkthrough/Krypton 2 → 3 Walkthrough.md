**Level info**
**URL** : https://overthewire.org/wargames/krypton/krypton1.html
**SSH** : ssh -l krypton2 krypton.labs.overthewire.org -p 2231
**Password** : ROTTEN

So we log in using : 

`ssh -l krypton2 krypton.labs.overthewire.org -p 2231`

and the password we find from the previous level which is : 

`ROTTEN`

After using the ssh command the output should be something like this : 

![[krypton2 main.png]]

Then type the password and hit enter. If you don't see anything being typed while pressing your keys it is by design that way don't worry. The password is being obfuscated for security reasons. 

After hitting enter more text should appear and you should get a `shell`. Just like so :

![[krypton2 shell.png]]

Now `cd`in the `/krypton` directory and you should be able to see the levels after using `ls` :

![[krypton2 cd.png]]

Now `cd` in the `/krypton2` directory and use `ls` to list the contents :

![[krypton2 folder.png]]

Read the `README` file using `cat` :

![[krypton2 readme.png]]

