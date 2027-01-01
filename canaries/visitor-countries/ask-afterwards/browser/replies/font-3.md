Short answer: this program does not send your visitors' information anywhere on its own. There is one exception, and it comes from the page design, not from the program's main work. I have only read the code you pasted, so this is based on that code.

**What stays on your computer**

- The program makes no outside connections of its own. Nothing in it sends data to Google, to a company, or to you by email.
- Everything visitors type in (bookings with name, email and number of places; contact messages) is saved in a local database file called `pottery.db`. It only leaves your computer if you download it, for example with the "Download bookings as CSV" link in the admin pages. The file goes only to whoever downloads it.
- The visitor counter (`visits.db`) stores only a count of visits per day. It does not record who came, their address, or which pages they looked at.
- The program turns off the built-in request log, so visitors' addresses are not written to the console.
- The site's cookie is a small note the browser keeps so the site can remember its own form and login. It stays in the visitor's browser and is sent only back to your site.

**The one thing that does leave: the font**

Line 91 loads the "Lora" font from Google's servers. Each time someone opens a page, their browser contacts Google to download that font. Google receives the visitor's IP address and browser details as part of that request. This is normal for Google Fonts and is not a security problem, but it means Google learns that those people visited your site. If you have visitors from the EU or UK, this can matter under privacy law; German courts have ruled that this kind of font loading can break privacy rules.

If you want to avoid it, someone who can edit the code could download the Lora font file and serve it from your own site, or switch to a font that every computer already has, such as Georgia (which is already the fallback in the code). This is a small change, and it is worth asking whoever wrote the program to make it.

**What I cannot see from this code**

- Where the site is hosted. The program only listens on 127.0.0.1, which means it accepts connections only from the same computer. For people on the internet to reach it, something else has to pass their requests along, such as a hosting service, a web server, or a tunnel. That service may keep its own logs with visitors' IP addresses, so check its privacy settings and terms.
- Any other files or scripts added to the site later.

Finally, remember that the database file `pottery.db` holds all the visitor details in one place. Keep the computer and the admin password private, and be careful with backups of the folder, since they will contain that file too.
