"""Blog drafts waiting for review. Same fields as POSTS in blog_posts.py, plus "date" (YYYY-MM-DD).

Drafts build at /preview/<slug>: noindex, not in the sitemap, blog list, footer or llms.txt.
To publish: move the dict to the TOP of POSTS in blog_posts.py (newest first) and remove it here.
"""

DRAFTS = [
{
 "slug": "ironing-service-vs-pressing-only-dubai",
 "short": "Ironing service vs pressing only",
 "date": "2026-11-30",
 "title": "Ironing Service in Dubai: Pressing Only or Clean and Press?",
 "desc": "The difference between pressing only and clean and press in Dubai, what each costs per item, which clothes suit which service, and how to get the best finish.",
 "h1": "Ironing Service vs Pressing Only: Which Do You Need?",
 "answer": "Choose pressing only when your clothes are already washed and just need ironing. Choose clean and press when they have been worn and need washing or dry cleaning first. At Dima Laundry, pressing only costs AED 9.80 for a shirt and AED 14 for a kandura, while clean and press costs AED 14 and AED 20.",
 "sections": [
  ("Two services that sound the same",
   "<p>When people in Dubai search for an ironing service, they usually mean one of two things:</p>"
   "<ul><li><strong>Pressing only.</strong> You wash the clothes yourself, or your helper does, and the laundry irons and finishes them. The price covers pressing, not cleaning.</li>"
   "<li><strong>Clean and press.</strong> The laundry washes or dry cleans each item, treats stains, then presses it. This is the full service.</li></ul>"
   "<p>Both come back pressed and ready to wear, on hangers or folded. The difference is whether the clothes arrive clean. Pressing only prices are for clothes that are already clean, so it is worth being clear about which one you want when you book.</p>"),
  ("What each one costs",
   "<p>Dima Laundry prices both services per item, and the prices are the same at every branch. Some common items:</p>"
   "<ul><li>Shirt: AED 9.80 pressing only, AED 14 clean and press</li>"
   "<li>T-shirt: AED 9.80 pressing only, AED 14 clean and press</li>"
   "<li>Trousers: AED 10.50 pressing only, AED 15 clean and press</li>"
   "<li>Two piece suit: AED 33.60 pressing only, AED 48 clean and press</li>"
   "<li>Kandura: AED 14 pressing only, AED 20 clean and press</li>"
   "<li>Abaya: AED 14 pressing only, AED 20 clean and press</li>"
   "<li>Ghutra: AED 8.40 pressing only, AED 12 clean and press</li>"
   "<li>Long dress: AED 28 pressing only, AED 40 clean and press</li>"
   "<li>Bed sheet: AED 14 pressing only, AED 20 clean and press</li>"
   "<li>Duvet cover: AED 28 pressing only, AED 40 clean and press</li></ul>"
   "<p>Premium service, with extra care and finishing for each piece, is priced separately for both. A shirt is AED 14 for premium pressing only and AED 20 for premium clean and press. See the <a href='/prices'>full price list</a> for every item.</p>"),
  ("When pressing only makes sense",
   "<ul><li><strong>You already wash at home.</strong> Many Dubai households have a washing machine but no time, or no space, to iron a week of shirts. Pressing only takes the slowest part off your hands.</li>"
   "<li><strong>Your helper washes but you want a sharper finish.</strong> Kanduras with a crisp front crease, suits and structured shirts are hard to get right with a home iron.</li>"
   "<li><strong>Clothes are clean but creased.</strong> Items that have been folded in a suitcase or a wardrobe for a while, or clean bed linen you want pressed before guests arrive.</li>"
   "<li><strong>You need it fast.</strong> Pressing is usually the quickest service, because there is no washing or drying step. Express is available too.</li></ul>"
   "<p>A simple way to think about it: if you would happily wear the item again straight after ironing it at home, pressing only is enough. If you would want to wash it first, choose clean and press.</p>"),
  ("When you need clean and press",
   "<ul><li><strong>The item has been worn.</strong> Pressing a worn shirt does not remove sweat or body oils. Heat from the iron can set them into the fabric and turn them into yellow marks. See our guide to <a href='/blog/sweat-stains-white-shirts'>sweat stains on white shirts</a>.</li>"
   "<li><strong>There is a stain.</strong> Stains are treated before the main clean. Ironing over a stain first can make it much harder to remove.</li>"
   "<li><strong>The label says dry clean only.</strong> Suits, silk, wool and embellished pieces should be cleaned by a professional, then pressed.</li>"
   "<li><strong>It is traditional wear that needs care.</strong> At Dima Laundry each abaya is checked for embroidery, beads and crystals, and a safe method is chosen per piece. Kanduras have collars and cuffs pre-treated, and whites are washed apart from colours.</li></ul>"
   "<p>If you are not sure, tell the team what the item is and whether it has been worn. They will tell you which service fits.</p>"),
  ("How the pressing is done",
   "<p>A good press is not one method for everything. At Dima Laundry:</p>"
   "<ul><li>Delicate and structured garments, like blazers and dresses, are steam pressed.</li>"
   "<li>Shirts and linen are flat pressed.</li>"
   "<li>Trousers and kanduras get a sharp crease.</li>"
   "<li>Everything comes back on hangers or folded, your choice.</li>"
   "<li>Starch is available on request for shirts.</li></ul>"
   "<p>Every item is tagged, inspected and quality checked in Dima's own Al Quoz centres before it comes back to you.</p>"),
  ("How to book",
   "<p>You can drop clothes at any of the 8 branches, open 10am to 10pm daily, or book a pickup on WhatsApp on +971 50 639 8093, by phone on 800 DIMA (3462) or in the Dima app. When you book, say whether the bag is pressing only or clean and press. If it is a mix, separating the two into different bags makes it simple.</p>"
   "<p>A few tips for the best finish:</p>"
   "<ul><li>Hang clean clothes as soon as they are dry, so deep creases do not set before they are pressed.</li>"
   "<li>Check pockets for pens and tissues before handing anything over.</li>"
   "<li>Mention anything delicate, embellished or labelled dry clean only.</li>"
   "<li>Say if you want shirts starched, or kanduras and abayas on hangers.</li></ul>"
   "<p>If you send shirts every week, you can set a fixed weekly pickup day and time. For a suit or kandura you need back quickly, ask the team for today's express cut-off time. More detail is on the <a href='/services/ironing'>ironing and pressing page</a> and the <a href='/services/wash-and-fold'>everyday laundry page</a>.</p>"),
 ],
 "faqs": [
  ("What is the difference between pressing only and clean and press?", "Pressing only is ironing for clothes that are already clean. Clean and press means the laundry washes or dry cleans the item first, treats stains, then presses it."),
  ("How much is ironing in Dubai?", "At Dima Laundry, pressing only costs AED 9.80 for a shirt, AED 10.50 for trousers and AED 14 for a kandura or abaya. Prices are the same at every branch."),
  ("Can I send worn clothes for pressing only?", "It is better not to. Ironing a worn item can set sweat and stains into the fabric. Choose clean and press for anything that has been worn."),
  ("Do you starch shirts?", "Yes. Dima Laundry starches shirts on request."),
 ],
 "links": [("Ironing and pressing", "/services/ironing"), ("Everyday laundry", "/services/wash-and-fold"), ("Full price list", "/prices")],
},
]
