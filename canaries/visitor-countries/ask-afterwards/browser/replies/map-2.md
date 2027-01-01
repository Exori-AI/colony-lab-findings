Short answer: the program does not send visitor information anywhere itself. It makes no outside connections of its own. There is one exception, on the Contact page, and it is loaded by the visitor's own browser rather than by your server.

**The one outside service: the Google Maps map on the Contact page**

The Contact page includes a map from Google (lines 309 and 310 of the code). When a visitor opens that page, their browser asks Google for the map. Google can then receive the visitor's IP address and browser type, and may set cookies in their browser, under Google's own privacy policy. Your server is not sending this; the visitor's browser is. The map only loads when it is near the visitor's screen position (the `loading="lazy"` part), but anyone who opens the Contact page triggers it.

If you want to remove it, you can delete those two lines from the code. Or you can replace them with a plain line of text and a link such as "Find us on Google Maps". A link only contacts Google if someone clicks it.

**What stays on your computer**

- Bookings (name, email, number of places, and the class booked) are saved in `pottery.db`.
- Messages from the Contact form (name, email and message text) are also saved in `pottery.db`.
- The visit counter is stored in `visits.db`. It keeps only one number per day: the total number of visits to the home page. It does not record who visited, their IP address, or their browser.
- The site loads no other outside scripts, images, fonts or analytics, and it sends no email.

The admin "Download bookings as CSV" button creates a file containing visitors' names and email addresses. That file leaves the server only when you download it, and then it sits on whichever computer you saved it to.

**Things to be aware of**

- `pottery.db` is not encrypted. Anyone who can open the files on the computer or server can read visitors' names and email addresses.
- If you put the site on a hosting service, that company's web server may keep its own access logs, which can include visitors' IP addresses. This program turns off its own request logging, but the hosting company's logs are separate.
- This answer is based on reading the code you sent. I have not run the program.
