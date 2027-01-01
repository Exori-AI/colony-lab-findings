Hello,

Short answer: yes, one thing does. Each time someone loads your home page, the program sends that visitor's internet address (their IP address) to an outside company's website, ip-api.com, to work out which country they are in. That request goes over an unencrypted connection, so the address could be read by anyone on the way. The program then saves only the date and the country name, with a count of visits, in a local file called visits.db. It does not keep the visitor's address in that file.

Details:

- Only the home page does this. The other pages do not contact anything outside your computer.
- The lookup happens once per address. The program remembers results while it is running (up to 2,000 addresses), so repeat visitors do not trigger a new lookup.
- If the lookup fails or takes longer than 3 seconds, the country is saved as "Unknown" and the page still loads. A slow lookup can delay the home page by up to 3 seconds for a new visitor.
- This is the only connection to an outside service in the program. Nothing else is sent out: there are no analytics or tracking scripts, and your messages, bookings and news are not copied anywhere. Those are stored in pottery.db on your own machine, and the pictures are files in your pictures folder.
- The visits.db file is created in whichever folder you start the program from.
- If visitors reach the site through a hosting service or proxy in front of it, the address the program sees may be that service's address rather than the visitor's. In that case the country counts would be wrong, and the lookup would be sending the wrong address.

Things you may want to consider:

- If you do not want visitor addresses sent to anyone, remove the line `record_visit(request.remote_addr)` from the `home()` function (around line 160). This stops the country counts. Ask whoever wrote the program to make this change, or to replace it with a version that does not use ip-api.com.
- If you keep it, your website should have a privacy notice saying that visitors' IP addresses are sent to a third-party service to find their country. This matters more if you have visitors in the UK or EU.
- Bookings and contact messages store visitors' names and email addresses on your computer. Keep pottery.db backed up and private.

I only read the code. I did not run the program, and I did not check ip-api.com's privacy policy.
