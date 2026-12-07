"""Blog drafts waiting for review. Same fields as POSTS in blog_posts.py, plus "date" (YYYY-MM-DD).

Drafts build at /preview/<slug>: noindex, not in the sitemap, blog list, footer or llms.txt.
To publish: move the dict to the TOP of POSTS in blog_posts.py (newest first) and remove it here.
"""

DRAFTS = [
{
 "slug": "ramadan-laundry-planning-dubai",
 "short": "Ramadan laundry planning",
 "date": "2026-12-07",
 "title": "Ramadan Laundry: How Dubai Families Can Plan the Month",
 "desc": "A simple Ramadan laundry plan for Dubai families: what to clean before the month starts, how to handle iftar linen and daily traditional wear, and how to avoid the pre Eid rush.",
 "h1": "Ramadan Laundry Planning for Families in Dubai",
 "answer": "Plan Ramadan laundry in three stages. Before the month, clean curtains, cushions and guest linen and get kanduras and abayas cleaned and pressed. During the month, set a fixed weekly pickup so daily wear keeps moving. Book Eid outfits early. Dima Laundry cleans and presses abayas and kanduras from AED 20 each.",
 "sections": [
  ("Why Ramadan changes your laundry",
   "<p>Ramadan shifts the whole rhythm of a Dubai household. Days are quieter, evenings are busy, and laundry piles up in different places than usual:</p>"
   "<ul><li><strong>More traditional wear.</strong> Kanduras, abayas, jalabiyas and sheilas are worn more often, for taraweeh, family visits and iftar invitations.</li>"
   "<li><strong>More hosting.</strong> Iftar and suhoor gatherings mean tablecloths, napkins, cushion covers and guest bed linen get used far more than in a normal month.</li>"
   "<li><strong>Less energy for chores.</strong> When you are fasting, an afternoon of ironing is the last thing you want to do.</li>"
   "<li><strong>A rush at the end.</strong> Everyone wants Eid outfits clean and pressed at the same time.</li></ul>"
   "<p>The families who get through the month without a laundry crisis usually do one thing differently: they plan it in stages instead of reacting to each pile.</p>"),
  ("Stage 1: before Ramadan starts",
   "<p>The two weeks before Ramadan are the best time to clear the big jobs, while laundries are still on normal demand.</p>"
   "<ul><li><strong>Curtains and majlis cushions.</strong> If you will host iftar, clean the room your guests will sit in. Dubai dust settles into curtains and cushion covers fast.</li>"
   "<li><strong>Carpets and rugs.</strong> A majlis rug that has not been cleaned for a year is worth sending now. Carpets need standard turnaround and cannot be rushed, so they should go first.</li>"
   "<li><strong>Guest bed linen and duvets.</strong> If relatives are staying, wash spare sheets and duvets before they arrive, not the night before.</li>"
   "<li><strong>Traditional wear you have not worn in months.</strong> Pull out the kanduras, abayas and jalabiyas you plan to wear, check them for marks and missing beads, and send them to be cleaned and pressed.</li>"
   "<li><strong>Alterations.</strong> If an abaya needs a new hem or a kandura needs taking in, book it now. Cleaning comes first, then the alteration, so it helps to leave time for both.</li></ul>"
   "<p>Tip: make a quick list per person of what they will wear in the first week. It is much easier to get those pieces ready in one batch.</p>"),
  ("Stage 2: during the month",
   "<p>The goal during Ramadan is to keep laundry moving in small, regular batches so nothing piles up.</p>"
   "<ul><li><strong>Set a fixed weekly pickup.</strong> Choose one day and time and send everything that has been worn that week. A regular slot means you never have to remember to book.</li>"
   "<li><strong>Rotate traditional wear.</strong> Keep at least two or three clean kanduras or abayas per person in the wardrobe while the others are at the laundry.</li>"
   "<li><strong>Treat food stains the same evening.</strong> Dates, laban, sauces and oil from iftar dishes are much easier to remove when fresh. Blot, do not rub, and rinse the area in cool water before it dries.</li>"
   "<li><strong>Keep perfume and oud off fabric.</strong> Put on perfume before you dress and let it dry. Oils sprayed straight onto a white kandura or a dark abaya can leave marks.</li>"
   "<li><strong>Wash table linen after each gathering.</strong> Food marks set if a tablecloth sits folded in a basket for a week.</li></ul>"
   "<p>For a quick reference on home washing, see our <a href='/blog/abaya-care-guide'>abaya care guide</a> and our guide to <a href='/blog/how-to-keep-kanduras-white'>keeping kanduras white</a>.</p>"),
  ("Stage 3: the last ten days and Eid",
   "<p>Demand for traditional wear peaks before Eid. Kanduras, abayas, dresses and home linen all arrive at once, so plan for it:</p>"
   "<ol><li><strong>Decide on Eid outfits early.</strong> Pick each person's outfit at least a week before Eid.</li>"
   "<li><strong>Send delicate pieces first.</strong> Embellished abayas, party dresses and anything with beads or crystals need careful handling. They should not be the last thing you book.</li>"
   "<li><strong>Confirm the ready date when you book.</strong> Ask the team when your items will be back, so there are no surprises.</li>"
   "<li><strong>Use express if you are late.</strong> Express service covers kanduras, abayas, dresses and everyday laundry. Ask on WhatsApp for today's cut-off time.</li></ol>"
   "<p>Our <a href='/blog/eid-laundry-booking-tips'>Eid laundry booking guide</a> covers the final week in more detail.</p>"),
  ("What Ramadan laundry costs at Dima",
   "<p>Dima Laundry prices per item, and the prices are the same at every branch. Some items families send most in Ramadan, cleaned and pressed:</p>"
   "<ul><li>Abaya: AED 20, or AED 30 for a delicate or embellished abaya</li>"
   "<li>Jalabiya: AED 20, or AED 30 for a delicate jalabiya</li>"
   "<li>Sheila or scarf: AED 12</li>"
   "<li>Kandura: AED 20, or AED 30 for wool</li>"
   "<li>Ghutra: AED 12</li>"
   "<li>Bed sheet: AED 20</li>"
   "<li>Duvet: AED 60</li>"
   "<li>Cushion case: AED 12 small or medium, AED 15 large</li>"
   "<li>Curtains: from AED 12 per square metre for chiffon, AED 15 standard and AED 20 blackout</li>"
   "<li>Carpets: from AED 30 per square metre</li></ul>"
   "<p>If your kanduras and abayas are already clean and only need ironing, pressing only is AED 14 each. Premium service, with extra care and finishing for each piece, is priced separately. For tablecloths and other items not listed here, ask the team or see the <a href='/prices'>full price list</a>.</p>"),
  ("How Dima handles traditional wear",
   "<p>Each abaya is checked at intake for embroidery, beads and crystals, and a safe method is chosen per piece: a gentle wash or a dry clean. Kanduras have collars and cuffs pre-treated, whites are washed apart from colours, and every kandura gets a sharp front crease. Wool kanduras and ghutras are priced and handled separately.</p>"
   "<p>Every item is tagged, inspected and quality checked in Dima's own Al Quoz centres. You can drop off at any of the 8 branches, open 10am to 10pm daily, or book a pickup on WhatsApp on +971 50 639 8093, by phone on 800 DIMA (3462) or in the Dima app. See the <a href='/services/abaya-kandura-cleaning'>abaya and kandura care page</a> for more.</p>"),
 ],
 "faqs": [
  ("When should I send laundry before Ramadan?", "Send big items like curtains, carpets and duvets in the two weeks before Ramadan, while demand is normal. Carpets and curtains need standard turnaround and cannot be rushed."),
  ("How much is abaya and kandura cleaning in Dubai?", "At Dima Laundry an abaya or a cotton kandura costs AED 20 to clean and press. A delicate abaya is AED 30 and a wool kandura AED 30. Pressing only is AED 14."),
  ("Can I set up a weekly laundry pickup during Ramadan?", "Yes. Choose a fixed day and time and Dima Laundry collects every week. Book on WhatsApp, by phone or in the Dima app."),
  ("What if I need my Eid outfit cleaned at the last minute?", "Ask about express service. It covers kanduras, abayas, dresses and everyday laundry. Message the team on WhatsApp for today's cut-off time."),
 ],
 "links": [("Abaya and kandura care", "/services/abaya-kandura-cleaning"), ("Eid laundry booking tips", "/blog/eid-laundry-booking-tips"), ("Curtain cleaning", "/services/curtain-cleaning"), ("Full price list", "/prices")],
},
]
