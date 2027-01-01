Short answer: the program itself does not send anything about your visitors to anyone. There is one exception, and it comes from the Contact page's embedded map, not from the program's own behaviour.

**1. The Google map on the Contact page (the one outside connection)**

The Contact page includes a map loaded from Google (the line beginning `<iframe src="https://www.google.com/maps...`). When a visitor opens that page, their own web browser fetches the map from Google. Google then receives what any website receives on a request: the visitor's IP address, their browser type, and it may set cookies in their browser. This is the only place a visitor's details leave your server.

Whether this matters depends on where your visitors live and what promises you make about privacy. If you have visitors in the UK or EU, you may need to mention it in a privacy notice. The simplest fix is to replace the embedded map with an ordinary link to Google Maps, which only contacts Google when someone clicks it. I can make that change if you want.

**2. Visit counting stays on your server**

The `record_visit` part of the program keeps a simple daily count of visits in a file called `visits.db`, in the same folder as the program. It does not record who visited, their IP addresses, or any cookies. Nothing is sent anywhere.

**3. Bookings and messages stay on your server**

When someone books a class or sends a message, their name, email address and text are saved in `pottery.db`, a file on your server. The program does not send emails and does not contact any other service. You read these in the admin pages, or download bookings as a spreadsheet file. That download goes to whichever computer you use to download it, so keep that file safe.

**4. Nothing else reaches out**

I read the whole program. It has no tracking or analytics scripts, no advertising, no external fonts and no external stylesheets. The only outside address in it is the Google map. The text uses ordinary fonts already on visitors' computers (Georgia).

**5. Cookies**

The site sets one cookie in each visitor's browser. It holds a code that stops fake form submissions, and it also remembers whether the admin is logged in. It is not used for tracking and is not sent to anyone else.

**Things to be aware of (not about sharing)**

- Visitor names and email addresses are stored in ordinary, unencrypted files on the server. Anyone who can open those files on the server can read them, so keep the server secure and the folder private.
- As written, the program only accepts connections from the same machine (`127.0.0.1`). For the public to reach the site, it has to sit behind a public web server or hosting service. That service will usually keep logs that include visitors' IP addresses. That is outside this program, so ask your host what they log and how long they keep it.

I checked this by reading the code, not by running the site, so treat it as a careful reading rather than a formal privacy audit. If you need a formal assessment for legal reasons, a privacy professional should review it.
