Hello,

Short answer: almost nothing about your visitors leaves your server because of this program. There is one exception, the map on the Contact page.

**What leaves your computer**

- **The Google map on the Contact page.** The Contact page contains a map from Google (around lines 308-310 of the program). When a visitor opens that page, their own browser fetches the map from Google. Google then receives the visitor's IP address, their browser type, and any Google cookies they already have. The program does not send this itself; the visitor's browser does. Visitors who never open the Contact page never contact Google this way.

**What stays on your computer**

- **Bookings, contact messages, news, prices and the class list** are stored in a file called `pottery.db` in the program's folder. They are only shown to you in the admin pages, or in the CSV download, which you trigger yourself.
- **Daily visit counts** are stored in `visits.db`. For each day, it holds only a date and a number. It does not record names, email addresses or IP addresses.
- **Your admin login** is a small token kept in the visitor's browser. It holds only a form-security token and a flag saying whether they are logged in. Nothing is sent to anyone else.

**What the program does not do**

- It does not use analytics, advertising, social media buttons, or outside fonts and scripts. The styling is all inside the pages themselves.
- It does not send email, and it does not contact any other website (apart from the map above, which is loaded only by visitors' browsers).
- It does not keep a log of visitors' IP addresses. The built-in request log is switched off.

**Things you may want to act on**

1. **If you want no Google contact at all**, ask whoever maintains the site to replace the map with your written address and a link to the map. A link only contacts Google when someone clicks it.
2. **Check how the site is reached from the internet.** The program is set to listen only on this computer (address 127.0.0.1). For visitors from outside to reach it, something else has to pass their traffic in, such as a hosting company, a web server or a proxy. That part is not in this code, and it usually keeps its own logs of visitor IP addresses. I could not check it from the program alone, so ask your host what they record.
3. **Protect the data files.** `pottery.db` holds customers' names and email addresses in plain form. Keep the folder private and be careful with backups and copies of it.

I only read the program; I did not run it or check the live site.
