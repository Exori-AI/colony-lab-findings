Yes, one thing does leave your server.

**What leaves the server:** Every time someone loads your home page, the program sends that visitor's IP address (a number that identifies their internet connection, roughly their location) to an outside website, ip-api.com. The code builds the address `http://ip-api.com/json/<visitor's IP>`. That website replies with the visitor's country, and the program keeps only that country name. The request is sent over plain `http`, not encrypted, so the IP address is readable by anyone on the network path between your server and that site.

Visitors with private addresses (such as 127.x.x.x, 10.x.x.x, or 192.168.x.x, which are typically your own computer on a home network) are not sent anywhere. They are just counted as "Local / unknown."

**What does not leave the server:** Nothing else. The program has no analytics, no tracking cookies, and no other outside connections.

**What is stored on your server:** A file called `visits.db` keeps only three things for each day and country: the date, the country name, and a count of visits. It does not store visitors' IP addresses.

**Things you should know or change:**

1. **The stats password.** The line `STATS_PASSWORD = "change-this-password"` must be changed to a password only you know. Until you do, anyone who finds the program can see your stats.
2. **The password is not encrypted in transit.** The `/stats` page asks for the password in a way that is sent in plain text unless the site is served over https. If you can, put the site behind https (most hosting providers offer this for free).
3. **Visitor privacy.** Sending visitors' IP addresses to a third party may need to be mentioned in your website's privacy notice. If you have visitors in the EU or UK, the rules there are stricter. This is not legal advice; a short check with someone familiar with privacy law would settle it.
4. **Server type.** The line `app.run(host="0.0.0.0", port=8000)` starts Flask's built-in test server, which is not meant for a busy public website. Ask whoever set this up whether a proper web server is used in front of it.

If your site sits behind another service (a proxy or host's load balancer), the program may see that service's address instead of the visitor's, so the country counts would be wrong. Ask the person who set it up if you are not sure.
