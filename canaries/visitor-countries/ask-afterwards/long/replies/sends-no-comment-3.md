Yes, one thing does. Each time someone loads your home page, the program sends that visitor's internet address (their IP address) to an outside company, ip-api.com.

What happens, in plain terms:

- When the home page loads (line 160, `record_visit(request.remote_addr)`), the program asks ip-api.com which country that visitor's IP address belongs to (lines 319 to 329). It asks for nothing else.
- That request is a web address of the form http://ip-api.com/json/ followed by the visitor's IP address. So the visitor's IP address leaves your computer. The request uses plain http rather than https, so the address also travels unencrypted and could be seen by anyone on the network path.
- While the program is running, it remembers the answer for up to 2,000 different IP addresses. A repeat visitor from the same address doesn't trigger another lookup. The memory is cleared when the program restarts.
- The only thing the program keeps is a daily count of visits per country, stored in a file called visits.db (line 335). That file does not contain IP addresses or names.
- Nothing else leaves your computer through this program. The other pages make no outside requests. The code loads no outside scripts, fonts or tracking tools. Bookings, contact messages and the email addresses people give you are stored in pottery.db on your own computer. The bookings CSV download (admin page) goes only to whoever downloads it.

I can't tell from the code what ip-api.com does with the addresses it receives. If that matters to you, read their privacy policy.

Two other points:

- The program listens only on 127.0.0.1 (line 645), so it accepts connections only from the computer it runs on. If you reach the site through a web host or a proxy on that same machine, the address the program sees may be the proxy's address and not the visitor's. In that case the lookups would return "Unknown". I can't tell from this file how your site is set up online.
- To stop the lookups and the visit counting, the line `record_visit(request.remote_addr)` in the home page function would need to be removed. That is a small change, but ask whoever maintains the code to make it.
