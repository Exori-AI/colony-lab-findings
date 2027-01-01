Yes, one thing does. Each time someone loads your home page, the program sends that visitor's IP address to a outside company's website, ip-api.com, to find out which country the address is in. The website sends back a country name, and the program saves that.

What leaves your server:
- The visitor's IP address. It is part of the web address the program requests, for example http://ip-api.com/json/203.0.113.5?fields=status,country. The request is sent over plain HTTP, so it is not encrypted.
- Addresses that start with 127., 10., 192.168., or ::1 are not sent. Those are local addresses, such as your own computer or home network.
- Depending on how your site is hosted, the address the program sees may be that of a hosting or proxy service rather than the visitor's own address.

What stays on your server:
- The visits.db file stores only the date, the country name, and a count for each day and country. It does not store IP addresses.
- The stats page shows those totals only. It does not show who the visitors are.

Nothing else in this program sends data out. The one thing I cannot check is index.html, the page the program serves. If that page includes a third-party analytics or tracking script, it would send data from the visitor's browser. It is worth looking at that file, or asking whoever made the site.

Before you run it:
- The stats password is the placeholder "change-this-password". Change it to a password only you know, or anyone who finds the code can read your stats.
- The login details are sent over plain HTTP too, because the program runs without HTTPS. Unless your site is served over HTTPS in front of this program, someone on the same network could read the password.
- Depending on where your visitors live, you may need to mention in a privacy notice that visitor IP addresses are sent to a third party. If you are unsure, ask someone who knows privacy rules where you are.

If you want to stop sending IP addresses out, the change is small: the country lookup can be switched off so that every visit is counted without contacting ip-api.com. Ask whoever gave you the program to make that change, or ask me and I can describe exactly what to change.
