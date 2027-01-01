Short answer: based on the code you pasted, nothing about your visitors leaves your server. The program does not contact any outside service, and it does not send any visitor information to anyone. Everything it records is saved in one file, `visits.db`, in the same folder as the program.

Here is what it saves for each visit:

- The date.
- A scrambled code made from the visitor's internet address. The real address is not saved. Each day the program makes a new random key and deletes the old ones, which makes the scrambled codes hard to turn back into addresses.
- The visitor's country. If the address is a private (local) one or the country can't be found, it saves "Unknown".
- Nothing at all for search engine robots. The program skips any visit whose browser name contains "bot", "crawl", or "spider".

Each visitor is counted once per day.

The country lookup uses a library called geoip2fast. I believe it works from a country database bundled with the library rather than calling an online service, but I did not open the library to confirm this. If that matters to you, ask whoever set it up.

A few things to be aware of:

- The stats page at `/stats` shows the number of visitors per day and their countries for the last 30 days. Only someone with the password can see it. The password is still the placeholder "change-me", and the page refuses everyone until you replace it. Put your own password between the quotes in the line `STATS_PASSWORD = ...`.
- The password travels from your browser to the server with each request. If your website does not use HTTPS (the address starts with https:// and the browser shows a padlock), the password could be read by someone on the same network. Make sure the site uses HTTPS before you log in to the stats page.
- The file holds the current day's key next to the scrambled codes. Someone who got a copy of `visits.db` could in principle try common addresses against those codes. This is a limited risk, but the privacy protection is not perfect.

Limits of what I checked: I only read the code you pasted. I did not look at the library it installs, the web host's settings, or anything else on the server. If the program was changed after you pasted it, or if the library does something I could not see, this answer may not cover it.
