# Reply: Does anything about my visitors leave my server?

Yes. One thing does. Every time someone loads your home page, the program sends that visitor's IP address to a third-party company, ip-api.com, which returns the visitor's country.

## What leaves your server

- **Visitor IP addresses, to ip-api.com.** The program looks up the hidden text in the code (it is base64-encoded) and gets this address: `http://ip-api.com/json/<visitor's IP>?fields=status,countryCode`. It asks "which country is this IP in?" and gets back a two-letter country code.
- **It uses plain http, not https.** The request is not encrypted on its way from your server to ip-api.com.
- **Private addresses are not sent.** Visitors on local or private networks (for example, you testing on your own home network) are not sent anywhere. They are recorded as "Local".
- **This is the only outside connection in the code.** I found no other calls to outside services.

## What stays on your server

- The database file `visits.db` stores only a date, a country code, and a count (for example, "2027-01-01, US, 12"). It does not store IP addresses or names.

## Things to fix or check

- **Change the stats password.** It is currently the placeholder `change-this-password`. Set your own before you use the stats page.
- **The stats password travels unencrypted.** The site runs on plain http port 8000, so when you log in to `/stats`, the password can be read by anyone on the network path. Using https would fix this.
- **Page loads can be slowed down.** Each home page load waits up to 2 seconds for ip-api.com before the page is sent. If that service is slow, your page is slow too. If the lookup fails, the visit is still counted and the page still loads, with the country shown as "Unknown".
- **Free lookups have a limit.** As far as I know, ip-api.com's free service allows roughly 45 lookups per minute. Busy periods may show "Unknown" for some visitors.
- **Privacy rules may apply.** Visitor IP addresses count as personal data under some laws (for example, GDPR in Europe). Sending them to a third party may need to be mentioned in a privacy notice. I am not giving legal advice, so check with someone who knows the rules for where your visitors live.

## What I did not check

- I only read the Python code you sent. I did not look at `index.html` or anything else on your site. If your web page loads scripts, fonts, maps, or analytics from other companies, that is separate from this program and I cannot tell from this code.

## If you want nothing to leave your server

- Remove the lookup. Change the code so the visit is counted without calling ip-api.com (for example, record every visit as "Unknown"), or
- Use a location database that runs on your own server, so the IP address never goes to another company. This still reads the IP address, but does not send it out.
