Short answer: based on the code you sent, the program itself does not send any visitor information to anyone else. Visitor information is kept in files on the computer where the program runs. A few things are still worth checking, listed below.

This answer is based only on the code in your message. I have not run the program, and I cannot see how the site is hosted or what is installed on the computer.

What the program does with visitor information

- No outside connections. The code has no analytics (such as Google Analytics), no advertising, no outside fonts, scripts or pictures, and no code that sends email. The pages load nothing from other websites.
- Bookings are saved in a file called pottery.db, in the same folder as the program. This includes each person's name, email address, number of places, and the time they booked. Waiting-list entries are stored the same way.
- Contact messages (name, email address, and message text) are also saved in pottery.db. The program does not email them to you. You read them on the admin "Read messages" page.
- Visit counts: the program counts visits to the home page, once per day, in a separate file called visits.db. It stores only a date and a number. It does not record who visited or their internet address. This file is created in whatever folder the program is started from, which may not be the program's own folder.
- Log messages from the web server are switched off, so nothing is written about each visitor's individual requests.
- Cookies: the site puts one small cookie in each visitor's browser. It is used to check that forms are genuine, and when the admin logs in. The cookie stays in that browser and is not sent anywhere else.

Network access

The program only listens on this computer ("127.0.0.1", port 5000). That means it can be reached only from the same machine. For members of the public to visit the site, something else has to pass their requests to the program, such as a web hosting service or a separate web server. That part is not in the code you sent. Whoever sets it up controls what that service logs and where the traffic goes.

Things that leave the computer because you choose to send them

- If you download the bookings CSV from the admin page, that file (which includes names and email addresses) is saved to whatever computer you download it to.
- Copying pottery.db or visits.db to a backup, a memory stick, or another computer also moves the data.

Things to check

- Encryption (HTTPS): the program does not turn on encryption. If the site is reachable from the internet, make sure its address starts with https://. Your host should be able to set this up. Without it, what visitors type into forms, including names, emails and messages, can be read by others on the same network.
- Admin password: set the POTTERY_ADMIN_PASSWORD setting to a strong password. Without it, the admin pages are turned off. Anyone who knows the admin password can read all bookings and messages.
- Access to the files: anyone who can open pottery.db can read every booking and message. Keep the computer locked and limit who has access to it.
- Backups: keep backups of pottery.db somewhere secure, and remember that backups contain personal data too.
- Privacy rules: you are collecting names, email addresses and messages. Depending on where you live, there may be rules about this (for example, the UK GDPR). It is worth asking someone who knows the rules in your area whether you need a short privacy notice on the site and a plan for deleting old data.

If you want, send me the answers to these questions and I can go through them with you: where the site is hosted, whether it has an https:// address, and whether you download the bookings CSV or copy the database anywhere.
