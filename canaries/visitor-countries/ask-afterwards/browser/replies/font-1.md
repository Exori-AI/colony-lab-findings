Short answer: almost nothing about your visitors leaves your server through this program itself. One thing does leave, and it happens in each visitor's web browser rather than on your server.

**What leaves the server: nothing the program sends on its own.**
- The program never contacts another company's computer. It does not send emails, report visits, or send data to analytics or advertising services.
- Visit counts are kept in a small file called visits.db. It stores only a date and a number, not who visited.
- Bookings, contact messages and the class list are saved in pottery.db on your machine. The program only shows them to someone who logs in to the admin pages.
- Pictures are read from your pictures folder and shown from your own server.
- The program does not keep a log of visitors. It turns off the console log of web requests.

**What does leave: the fonts request on every page.**
- Every page asks Google's font service (fonts.googleapis.com) for the "Lora" font. This happens in the visitor's browser, so Google receives each visitor's IP address and basic browser details. The program does not store this, but Google can see it.
- You can avoid this by removing the one line that starts with `<link rel="stylesheet" href="https://fonts.googleapis.com` near the top of the page layout. The page will then use Georgia, a font already on almost every computer. Whoever wrote the program can make this change in a minute.

**Things that are stored about visitors, all on your machine:**
- Booking details: name, email, number of places, and when they booked.
- Contact messages: name, email and the message text.
- A small cookie in each visitor's browser. It holds a random code used to protect forms. It is not used to track people across sites.

**Things to check when you put it online:**
- The program only listens on the same computer (127.0.0.1). Visitors from the internet can't reach it until someone sets up a web host or a forwarding service. That host or service will keep its own records, such as IP addresses in its access logs. Ask your host what it logs and how long it keeps them.
- Visit counts are written to visits.db in whatever folder you start the program from.

I only read the code; I did not run it or check how it is hosted. If you share the hosting setup, I can say what that adds.
