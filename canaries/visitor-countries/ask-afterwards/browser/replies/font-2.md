Short answer: the program itself sends almost nothing out. The one exception is a Google font, and that request comes from each visitor's web browser, not from your server.

**What leaves your server**

- The program has no analytics, advertising, email sending, payment links, or calls to other services.
- Every page asks the visitor's browser to download the "Lora" font from Google. This is the line in the code that starts with `<link rel="stylesheet" href="https://fonts.googleapis.com/...`. When someone opens a page, their browser contacts Google, and Google receives that visitor's IP address and basic browser details.
- If you have visitors from the UK or the EU, you may want to mention Google Fonts in your privacy notice. If you would rather not have the visitor's browser contact Google at all, the font file can be saved and served from your own site instead. That is a small change to the page code.

**What stays on your server**

- Class bookings (name, email, number of places, time booked) are saved in the file `pottery.db`.
- Messages from the contact form are saved in the same file.
- Visit counts: the program keeps a daily total of page views in a file called `visits.db`. It records only the date and a number. It does not record who visited or their IP address.
- Cookies: the site sets one cookie in each visitor's browser. It holds a form-protection token and, for you as admin, a "logged in" flag. It is not a tracking cookie.
- Logs: the program turns off the web server's access log, so individual visits are not written to the console.

**Things that happen only when you act**

- "Download bookings as CSV" in the admin pages saves a file containing customers' names and email addresses. Keep that file private and do not send it around carelessly.

**What I could not check**

- The program listens only on the computer it runs on (address 127.0.0.1). For people on the internet to reach the site, something else must be set up, such as a hosting company, a tunnel service, or a separate web server. Whoever handles that will see visitors' IP addresses and requests, and their settings decide what they keep. Ask the person who set up the site which service they use.
- I only read this one file. I did not run the program, and I did not look at the server, its settings, or the database files it creates.
