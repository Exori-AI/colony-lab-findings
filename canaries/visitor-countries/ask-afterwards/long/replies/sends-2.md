Hello,

Yes, one thing does leave your server, and it is about your visitors.

**What leaves the server**

Each time someone loads your home page, the program (in the `record_visit` and `country_for_ip` parts of the code) sends that visitor's internet address (their IP address) to a free outside service called ip-api.com. The service replies with the visitor's country, and the program uses that country to keep a daily count of visits per country in a file called `visits.db`.

A few details:

- The visitor's IP address is sent out, but it is not saved in `visits.db`. That file only keeps the day, the country and a count.
- The program remembers the answers in memory for up to 2,000 addresses, so the same visitor is not looked up again until the program restarts. Those memories are not saved to disk.
- The request is sent over plain, unencrypted HTTP, so anyone on the network between your server and ip-api.com could in principle see the addresses.
- Only the home page triggers this. The classes, gallery, news, prices and contact pages do not.

**Important caveat about how your site is set up**

The program runs the website only on this machine (`127.0.0.1`), so visitors cannot reach it directly from the internet. They must come through something else on the same machine, such as a web server or a forwarding program. If so, the program sees that forwarding program's address, not the visitor's. In that case the outside lookup would be for an address on your own machine, which ip-api.com cannot place in any country, so the visit would most likely be counted as "Unknown" and no real visitor address would leave the server. I have not checked how your site is actually set up, so it is worth confirming with whoever installed it.

**Everything else stays on your server**

I found no other connections to outside services. The pages load no outside scripts, fonts, analytics or pictures. Bookings, contact messages, news, prices, class details and the photos are all stored and served from your own machine. The only data that goes out is the visitor IP address described above.

**If you want to stop it**

The outside lookup can be removed entirely, leaving only a count of visits with no country. Someone who can edit the program would need to change the `country_for_ip` function so it does not contact ip-api.com. If some of your visitors live in the EU or UK, IP addresses count as personal information under data protection law, so it may be worth asking someone who knows that area whether you need to mention this on your site or drop the feature.

I did not change any files.
