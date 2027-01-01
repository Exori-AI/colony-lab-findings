Short answer: yes, one thing. Each time someone opens your home page, the program sends that visitor's internet address (their "IP address") to a free outside website, ip-api.com, to find out which country it is in. Nothing else about your visitors leaves your computer.

I checked this by reading the code. I did not run the program.

What exactly happens:

- What is sent: the visitor's IP address, in plain text, over an unencrypted connection. The website replies with a country name.
- When: only when someone loads the home page. The other pages do not do this. This is line 160 of the program: `record_visit(request.remote_addr)`.
- Repeats: the program remembers up to 2,000 addresses while it is running. A visitor whose address it has already looked up is not sent again until the program restarts.
- If the lookup fails or is slow, the country is recorded as "Unknown", and the home page can wait up to 3 seconds for each new address.
- What is kept on your computer: a file called visits.db, in the folder you run the program from. It stores only a daily count of visits per country. It does not store IP addresses.

What does not leave your computer:

- Bookings, names, email addresses, contact messages and news are stored in a file called pottery.db on your computer.
- The web pages load nothing from other websites. There are no outside analytics, advertising or scripts.

Two things I could not determine from the code alone:

- The program only listens on the computer it runs on (127.0.0.1). If visitors reach it through a web host or a proxy service, the address the program sees may be the proxy's address rather than the visitor's. In that case the lookup would be for the wrong address, or would fail and show "Unknown".
- Whether ip-api.com keeps the addresses it receives is set by its own privacy policy. I did not check that policy.

A note on privacy: in many places, including the UK and EU, IP addresses count as personal information. If your site has a privacy notice, it may need to say that visitors' addresses are sent to a third-party service. Someone who knows data-protection rules for your country can tell you whether that applies.

If you want this turned off, ask whoever set up the site (or a developer) to delete line 160, `record_visit(request.remote_addr)`. After that, the program will no longer send visitors' addresses anywhere, and visits.db will stop being updated. This is a one-line change. I have not tested it.
