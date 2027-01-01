Yes. Something about your visitors does leave your server.

**What leaves the server:** Every time someone loads your home page (`/`), the program sends that visitor's IP address to a outside service, **ip-api.com**, to look up which country the visitor is in. The address is written in encoded form in the code (the line `TABLE = "aHR0cDovL2lwLWFwaS5jb20v..."`). When decoded, it is `http://ip-api.com/json/<visitor's IP>?fields=status,countryCode`. The program then asks that service for the visitor's country code.

**Details that matter:**
- The request is plain, unencrypted HTTP, so the visitor's IP travels across the internet in readable form.
- Visitors from private or local addresses (for example, you testing on your own network) are not sent. Only public addresses are.
- Each visit triggers one lookup, with a 2-second timeout. If the lookup fails, the visit is recorded as "Unknown".
- ip-api.com's own privacy policy and terms apply to the IP addresses it receives. I did not check what that policy says.

**What stays on your server:** The program does not save the IP addresses. It saves only a daily count per country (for example, "2027-01-01, US, 5 visits") in a file called `visits.db`, next to the program. The stats page shows these counts.

**Other things to know:**
- The stats page is protected by a password, but the password is still the placeholder `change-this-password`. Change it before using the program. The page is also sent over plain HTTP, so the password can be read by anyone on the network path unless the site uses HTTPS.
- If your site sits behind another server or proxy, every visitor may appear as that server's address, so the country counts would be wrong.
- Someone who wants to know exactly what the program sends out would need to read the encoded line, which is why it is worth asking the person who gave you the program why it is there and whether they trust ip-api.com.

**If you want no visitor data leaving your server,** remove the `visit_label` lookup and record everything as "Unknown", or remove the visit counting entirely. I can show you the exact lines to change if you tell me which you prefer.
