**Level info**
**URL** : https://overthewire.org/wargames/krypton/krypton0.html

This is the information on the landing page in the Official OverTheWire site :

![[krypton0 main.png]]

We are provided a sting encoded with base64, the decoded sting is the password to the next level. We can use external tools like [CyberChef](https://toolbox.itsec.tamu.edu/) to decode the sting . 

From the `Operations` segment we drag and drop the option `From Base64` to the `Recipe` segment. Just like so :

![[krypton0 base64.png]]

Then in the `Input` segment we paste the sting provided in the [Krypton 0](https://overthewire.org/wargames/krypton/krypton0.html) info page 

![[krypton0 input.png]]

The `Output` segment should display the decoded string. 

![[krypton0 final.png]]

And there you have it. Enjoy the next level.

**Next Level** : [[Krypton 1 → 2 Walkthrough]] 