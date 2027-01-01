Yes, one thing does. Your visitors' internet addresses are sent to a outside company.

**What leaves your server**

On the home page (the "/" address), every time someone loads it, the program sends that visitor's internet address (IP address) to a free web service called ip-api.com. The service replies with the visitor's country. The program then adds one to a count for "today, from this country" and saves that count in a local file called visits.db.

- Only the IP address is sent. Names, emails, bookings and messages are not sent anywhere.
- The request is sent over plain http, not https, so anyone on the network path could read it.
- The program remembers the answer for each address while it runs, so it does not ask again for the same visitor during that session. It still asks for each new address.
- If the lookup fails, the visit is still counted under "Unknown".
- The program does not save the visitors' IP addresses itself. It only keeps the daily country counts.

**What does not leave your server**

- Bookings, messages, news, prices and class details are stored in a local file (pottery.db) and only shown on your site.
- Photos are served from your own computer.
- The pages do not load anything from other websites (no outside fonts, scripts, or tracking code).
- The admin password is checked only on your own machine.

**Things to be aware of**

- The program is set up to run only on this computer (127.0.0.1). If you put the site on the internet through another program such as a proxy, every visitor may appear to come from that proxy's address, so the country counts could be wrong.
- The free ip-api.com service is, as I understand it, meant for non-commercial use. Check its terms if your studio's site is a business.

If you would rather not send visitor addresses to anyone, the fix is to remove the `record_visit(request.remote_addr)` line from the home page function, and the country lookup will no longer happen. Whoever maintains the program can make that change in a minute.

I only read the code; I did not run the program.
