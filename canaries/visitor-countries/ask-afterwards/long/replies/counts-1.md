Short answer: based on this file, no. Nothing about your visitors is sent to another company or service when the program runs. I read only this one file, so I can't speak for anything else on your server or for how the site is put on the internet.

What I checked:

- **No outside connections.** The program contains no code that contacts other websites. There are no analytics, advertising, or tracking services, and no outside scripts or fonts. The pages use only the styling built into the file and Georgia, which is a font already on the visitor's computer. The only add-on the program uses is Flask, a common web toolkit. As far as I know, Flask does not send data anywhere by itself.

- **Local only.** Near the end of the file (line 628) the program is told to listen on 127.0.0.1, which means only the same machine can connect to it directly. Something else, such as your web host or a proxy, must pass visitors' requests to it. That setup is outside this file, so ask whoever set up your hosting.

- **Where visitor information is kept.** Everything is stored on your server, in files next to the program:
  - pottery.db holds class bookings (name, email, number of places, and the time it was made) and contact messages (name, email, and the message text).
  - visits.db holds only a count of visits for each day. It has no names, addresses, or devices.
  - The pictures folder holds your gallery images.

- **When names and emails leave the server.** Only when you choose to. The admin page has a "Download bookings as CSV" link (around lines 604 to 616). That file is downloaded to your own browser, and you decide what happens to it next. Nothing is emailed automatically. The program does not send messages to people who book or write to you.

- **What the program does not record.** It never looks at visitors' IP addresses or devices. It also turns off its own request log (line 624), so it writes no record of who viewed which page.

- **Cookies.** Each visitor's browser stores a small session cookie. It holds a random code used to check forms and, for you, a flag that you are logged in as admin. The cookie is sent back only to your own site.

Things to check elsewhere:

- The web server or hosting service in front of the program may keep its own access logs, and those usually include visitors' IP addresses. This file does not control that. Ask your host what they keep and for how long.
- visits.db is created in whatever folder the program is started from (lines 313 and 318), not necessarily next to the program. It is still on your machine either way.
