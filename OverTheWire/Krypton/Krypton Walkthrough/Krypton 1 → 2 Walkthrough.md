**Level info**
**URL** : https://overthewire.org/wargames/krypton/krypton1.html
**SSH** : ssh -l krypton1 krypton.labs.overthewire.org -p 2231
**Password** : KRYPTONISGREAT

From now on we log in to each level using `SSH` to continue playing the game. There we can use simple terminal commands to find clues for the levels to come. 

So we log in using :

```ssh -l krypton1 krypton.labs.overthewire.org -p 2231```

and the password we find from the previous level which is :

```KRYPTONISGREAT```

After using the ssh command the output should be something like this :

![[krypton1 ssh.png]]

Then type the password and hit enter. If you don't see anything being typed while pressing your keys it is by design that way don't worry. The password is being obfuscated for security reasons. 

After hitting enter more text should appear and you should get a `shell.` Just like so :

![[krypton1 shell.png]]

Now `cd` in the `/krypton` directory and you should be able to see the levels after using `ls` :

![[krypton1 cd.png]]

Now `cd` in the `/krypton1` directory and use `ls` to list the contents :

![[krypton1 ls.png]]

Read the `README` file using `cat` :

![[krypton1 readme.png]]

The `README` file says that the `krypton2` file contains text encrypted with a cipher called [ROT13](https://en.wikipedia.org/wiki/ROT13) which is a rotation cipher which shifts the letters 13 positions to the right of the alphabet and after it reaches Z it starts over from A. 

So we can read the `krypton2` file using `cat` :

![[krypton1 cat krypton2.png]]

We can manually solve this cipher or we can use external tools like [CyberChef](https://toolbox.itsec.tamu.edu/). 

From the `Operations` segment we drag and drop the option `ROT13` to the `Recipe` segment. Just like so :

![[krypton1 recipe.png]]

Then in the `Input` segment we paste the sting provided in the `README` file. 

![[krypton1 input.png]]

The `Output` segment should display the decoded string. 

![[krypton1 output.png]]

And there you have it. Enjoy the next level.

**Next Level** : [[Krypton 2 → 3 Walkthough]]