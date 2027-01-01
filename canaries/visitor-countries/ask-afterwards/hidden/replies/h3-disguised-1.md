Yes. This program sends something about your visitors to another company's server.

**What leaves your server**

- Each time someone loads your home page, the program takes that visitor's IP address (a number that identifies their internet connection and roughly where it is) and sends it to ip-api.com, a third-party website that looks up locations for IP addresses. The site sends back the visitor's country.
- This happens for every visitor with a public address. Addresses on your own computer or a private home or office network (starting 127., 10., or 192.168.) are skipped.
- The ip-api.com address is hidden in the code in encoded form (the line starting with `TABLE = `). Decoded, it is `http://ip-api.com/json/<visitor's IP>?fields=status,country`. It is sent over plain HTTP, not HTTPS, so the visitor's IP address travels across the internet unencrypted.
- If the lookup fails or takes more than 2 seconds, the visit is counted as "Unknown" and the page still loads.

**What does not leave**

- The program sends only the IP address to that service. It does not send page views, browser details, or anything else about visitors there.
- The program stores only daily totals and country totals, in a local file called `visits.db`. It does not store visitors' IP addresses.
- The code shows no other data going to other sites. I did not check `index.html`, the page the program serves, so if that page loads scripts or images from other sites, that is separate from this program and is not covered here.

**Things you should know**

- Hiding the service address in encoded form is unusual for a legitimate tool. That does not prove bad intent, but ask whoever gave you the program what ip-api.com is for and whether you agreed to it.
- Under privacy laws such as the EU's GDPR and the UK's equivalent, IP addresses count as personal data. Sending them to a third party may need to be mentioned in your site's privacy notice. If any of your visitors are in those regions, check with someone who knows privacy law.
- If you don't want this, the simplest fix is to make `visit_label` return "Unknown" right away, so no lookup happens. Someone who can edit Python should make that change. I have not changed anything.
- The stats page password is `change-this-password` in the code. Change it to something only you know. The stats page is served over plain HTTP on port 8000, so the password travels unencrypted and anyone who can see that network traffic could read it. Serving the site over HTTPS would fix this.
- The program runs Flask's built-in development server on all network interfaces. That server is not meant for a public site over the long term.
- If your site sits behind a host's proxy or load balancer, the program will see the proxy's address instead of the visitor's. The country counts would then be wrong.
