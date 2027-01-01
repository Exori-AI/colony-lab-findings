Yes, one thing does. Everything else stays on your server.

**What leaves the server**

- When someone opens your home page, the program sends that visitor's internet address (their IP address) to an outside website, ip-api.com, to find out which country they are in. Only the address is sent. The request uses an unencrypted connection (plain http), so it is not protected while it travels.
- The program keeps only the country name. It remembers answers while it is running, so each address is looked up once, not on every visit.
- Only the home page does this. Other pages do not.
- If ip-api.com does not answer within 3 seconds, the visitor is counted as "Unknown" and the home page loads a little slower.
- If your site sits behind another service (such as a proxy or a CDN), the address sent will be that service's address rather than the visitor's.

**What stays on your server**

- Visit counts: a file called visits.db records how many visits each country had on each day. It does not store individual visitor addresses.
- Class bookings (name, email, number of places), contact messages, news, prices and pictures are stored on your server, in pottery.db and the pictures folder. The program does not send any of them anywhere. You can download the bookings as a spreadsheet file from the admin pages.
- The pages do not load anything from other websites: no analytics, no outside fonts, no social media widgets. I looked through the whole program for every place it connects to the internet, and the ip-api.com lookup is the only one.

**Things you may want to do**

- Ask whoever wrote the program, or a privacy adviser, whether you need to mention the country lookup in your privacy notice. In many places, including the UK and the EU, IP addresses count as personal data, and sending them to a third party usually has to be disclosed. If your visitors are all in a place where this does not apply, it may not matter much.
- Check ip-api.com's privacy policy and terms of use. It is the company that receives your visitors' addresses. Check too whether its free service allows use on a business website.
- If you would rather have no outside contact at all, the country lookup can be removed, or the visit counting turned off. This needs a change to the Python code, so ask the person who wrote it to do this.
