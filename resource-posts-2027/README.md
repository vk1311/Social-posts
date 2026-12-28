# Resource posts 2027

DRAFT. Nothing here is posted, scheduled or approved. Dates are suggestions.

Each post gives away something useful, then points to the full free version on the brand's own site. One folder of pictures and one captions file per brand. Every post has five feed pictures (4:5), one story (9:16), alt text, and a caption for Instagram, Facebook, LinkedIn and TikTok.

File names keep the first date a post was planned for. The date in the table is the one that counts.

The suggested dates match the list file behind each brand's /links page. If you move a post, move its dates in that list too.

| Brand | Suggested date | Post | Free resource |
| --- | --- | --- | --- |
| Staffkin | Mon Jan 18 | the free 2027 HR calendar | staffkin.com/compliance-calendar |
| Staffkin | Fri Jan 22 | the first-day paper pile | staffkin.com/guides/new-employee-paperwork |
| Staffkin | Mon Jan 25 | a letter for the landlord | staffkin.com/tools/hr-letter-maker |
| Staffkin | Fri Feb 19 | the workers' comp report | staffkin.com/wcb-premium-calculator |
| Staffkin | Mon Feb 22 | “We’ll manage” | staffkin.com/tools/hiring-delay-cost |
| Staffkin | Fri Mar 5 | the Friday “trial” | staffkin.com/guides/unpaid-trial-shifts |
| Staffkin | Fri Mar 19 | “When do I get a raise?” | staffkin.com/pay-step-builder |
| Staffkin | **HOLD, no date** | days your team may be marking | staffkin.com/compliance-calendar |
| Keegix | Mon Jan 18 | 7 house rules to copy | keegix.com/tools/house-rules-generator |
| Keegix | Fri Jan 22 | guests arriving in the snow | keegix.com/check-in-instructions/winter-arrival |
| Keegix | Sun Jan 24 | the last-morning chore list | keegix.com/tools/checkout-checklist |
| Keegix | Mon Feb 1 | “Could we stay until 2?” | keegix.com/guest-messages/late-checkout-request |
| Keegix | Tue Feb 16 | “Is it on fire?” | keegix.com/house-manual/heat-pump |
| Keegix | Wed Mar 3 | the two-star review | keegix.com/guest-messages/bad-review-response |
| Waypoint | Mon Jan 18 | who still owes you | waypointns.ca/free-tools/excel-templates |
| Waypoint | Wed Jan 20 | ten things on a quote | waypointns.ca/guides/what-to-put-on-a-quote |
| Waypoint | Thu Jan 28 | working 45, charging for 25 | waypointns.ca/free-tools/hourly-rate-calculator |
| Waypoint | Mon Feb 8 | fee or deposit | waypointns.ca/free-tools/no-show-cost-calculator |
| Waypoint | Mon Feb 22 | “2% a month” | waypointns.ca/free-tools/deposit-and-late-fee-calculator |
| Waypoint | Tue Mar 9 | where the week went | waypointns.ca/time-check |
| NeatBookings | Tue Jan 19 | “When are you free?” | neatbookings.com/tools/availability-message-generator |
| NeatBookings | Thu Jan 21 | a booking page for groomers | neatbookings.com/templates/dog-groomers |
| NeatBookings | Fri Jan 29 | the line that moves a no-show | neatbookings.com/tools/no-show-cost-calculator |
| NeatBookings | Tue Feb 16 | six places for your booking link | neatbookings.com/tools/best-time-to-share-your-booking-link |
| NeatBookings | Wed Mar 3 | 3 booking mistakes for tutors | neatbookings.com/templates/tutors |
| NeatBookings | Thu Mar 11 | your name or the shop’s name | neatbookings.com/tools/booking-link-name-checker |

**HOLD** means: do not post until the "Days your team may be marking" section is live on staffkin.com/compliance-calendar.

NeatBookings has no social pages of its own. Its posts go out on Waypoint’s pages, so its captions name neatbookings.com instead of “link in bio”.

Captions: `CAPTIONS-staffkin.md`, `CAPTIONS-keegix.md`, `CAPTIONS-waypoint.md`, `CAPTIONS-neatbookings.md`.

To draw the pictures again, from `source/`: `FONTS=<folder of open fonts> node render.js staffkin` (also `staffkin2`, `keegix`, `waypoint`, `neatbookings`). To write the captions again: `node alt.js > alt.json && python3 captions.py alt.json`.
