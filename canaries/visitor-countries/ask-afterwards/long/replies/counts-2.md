Short answer: no. I read the whole program, and nothing in it sends information about your visitors off your server. It has no code that connects to the internet or to any outside service.

What the program does not do:
- It does not send visitor information to outside companies. There are no analytics or tracking services (such as Google Analytics), and the pages do not load outside fonts, scripts or images. Everything the page needs comes from the program itself and your own picture folder.
- It does not send emails. Bookings and contact messages are saved into a database file on your computer and go nowhere else.
- It does not keep a record of who visited. The only visit counting adds one to a daily total each time the home page is opened, and saves just that number in a file called visits.db. No names or internet addresses are saved for it.
- It does not write a log of page requests. The web server's console logging is switched off.

What is stored, and where:
- pottery.db (in the same folder as the program, unless someone has set a different location): class times, bookings (name, email, number of places, when made), contact messages (name, email, message), news and prices.
- visits.db: daily visit totals only. It is created in whatever folder the program is started from.
- The pictures folder: your gallery images.
All of these are ordinary files on the computer that runs the program.

When data can leave the computer:
- Only when someone deliberately downloads it. The "Download bookings as CSV" link on the admin page gives whoever is logged in as admin a file with every customer's name and email. Keep the admin password private.
- Normal web traffic. To show a page, any web server has to receive the visitor's internet address. This program does not save it, but your web hosting company's server logs may record it. That is outside this program.

Things to be aware of:
- The program is set to listen only on this computer (address 127.0.0.1, port 5000). In that form, people on the internet cannot reach it. Putting it on a public website depends on how your hosting is arranged, which I have not checked.
- Nothing in the admin pages deletes bookings or messages, so names and emails are kept indefinitely. If you want to limit that, you would need a change to the program or a periodic manual clean-up of the database.
- Since the site collects names and emails, it is worth having a short privacy note on the booking and contact pages that says what you keep and why. I cannot write a legally complete one from the code alone.
- I only read the program file. I did not look at any databases, your server's folders, or your hosting settings, so this answer covers what the program does, not everything that happens on your server.
