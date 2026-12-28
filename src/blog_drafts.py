"""Blog drafts waiting for review. Same fields as POSTS in blog_posts.py, plus "date" (YYYY-MM-DD).

Drafts build at /preview/<slug>: noindex, not in the sitemap, blog list, footer or llms.txt.
To publish: move the dict to the TOP of POSTS in blog_posts.py (newest first) and remove it here.
"""

DRAFTS = [
    {
        "slug": "choose-commercial-laundry-partner-dubai",
        "short": "Choosing a commercial laundry",
        "date": "2026-12-28",
        "title": "How to Choose a Commercial Laundry Partner in Dubai: What to Ask Before You Sign",
        "desc": "A practical checklist for Dubai hotel, restaurant, clinic, spa and facility managers: what to check and what to ask a commercial laundry before you sign, from pricing and counts to stains, sorting and invoicing.",
        "h1": "How to Choose a Commercial Laundry Partner in Dubai: What to Ask Before You Sign",
        "answer": "Choose a commercial laundry in Dubai by checking how it works, not just its rate. Ask where your items are cleaned, how collections are scheduled, how items are counted and sorted, how stains are handled, how pricing is quoted and how you are invoiced. Dima Laundry processes commercial work in its own Al Quoz centres, which run 24 hours, on scheduled collections.",
        "sections": [
            ["Why the choice matters more than the rate",
             "<p>Most businesses only think hard about their laundry when something goes wrong. Linen runs short before a busy weekend. Uniforms come back a day late and staff start a shift in yesterday's shirt. A stained napkin reaches a guest's table. Each of these costs more than the few dirhams you might save on a cheaper rate.</p>"
             "<p>A commercial laundry partner touches your operation several times a week. It decides whether your housekeeping, kitchen or front of house team has what it needs when it needs it. So before you sign, look at how the laundry actually runs:</p>"
             "<ul><li>Where and how your items are cleaned</li><li>How collections and returns are scheduled</li><li>How items are counted, tagged and sorted</li><li>How stains and damage are handled</li><li>How you are quoted and invoiced</li><li>Who you talk to when something needs fixing</li></ul>"
             "<p>The sections below turn each of these into questions you can put to any laundry you are considering, including us.</p>"],
            ["Where your items are cleaned",
             "<p>Start with the most basic question: <strong>who actually washes your linen?</strong> Some laundries collect from you and pass the work on to another plant. That adds a handover, extra transport time and one more place for items to go missing.</p>"
             "<p>Ask:</p>"
             "<ul><li>Do you clean everything in your own facility, or send any of it out?</li><li>Where is the facility, and what hours does it run?</li><li>Can I see where my items will be processed?</li><li>What types of items does the facility handle every day?</li></ul>"
             "<p>Dima Laundry has served Dubai since 2001 and cleans in its own centres in Al Quoz. The Al Quoz 3 head office, Al Quoz 4 and Al Quoz Facility 3 are all open 24 hours, and Facility 3 handles linen, towels, uniforms, carpets and guest laundry. Every item is tagged, inspected, cleaned, pressed and quality checked in these centres.</p>"],
            ["Collections, counts and sorting",
             "<p>A good rate means little if your linen arrives at the wrong time or in one mixed pile. Ask how the day to day logistics work for a business like yours:</p>"
             "<ul><li><strong>Schedule.</strong> Are collections on fixed days, per checkout, or both? What happens when you have an unusually busy week?</li><li><strong>Counts.</strong> Are items counted when they leave your site and when they come back? Will you get a written record to check against?</li><li><strong>Tagging.</strong> For uniforms, can each piece be tagged by name or staff number so it goes back to the right person?</li><li><strong>Sorting and packing.</strong> Can items come back sorted the way your team uses them: by department, by unit or by room type?</li><li><strong>Pickup points.</strong> Can the laundry collect from your site, from staff accommodation or from your cleaning contractor?</li></ul>"
             "<p>What Dima Laundry offers depends on the type of business:</p>"
             "<ul><li><strong>Hotels and serviced apartments:</strong> collections on a fixed schedule, counts recorded for every collection.</li><li><strong>Holiday homes and Airbnb:</strong> pickups per checkout or on a weekly route, linen bagged per unit, and collection from your cleaning team if you prefer.</li><li><strong>Corporate uniforms:</strong> tagged by name or staff number, collected from site or staff accommodation and returned sorted by department.</li><li><strong>Clinics:</strong> scheduled collections and sealed packing on return.</li><li><strong>Salons, spas and gyms:</strong> fixed weekly collections, towels returned soft and folded.</li></ul>"],
            ["Stains, damage and quality",
             "<p>This is where you find out whether a laundry understands your business. A restaurant fights grease. A salon fights hair dye. A spa fights massage oil. A hotel fights make-up and food on pillow cases. Ask:</p>"
             "<ul><li>How do you deal with the stains we see most often?</li><li>Are stains treated before the main wash, or only if they survive it?</li><li>Do you check items before they come back, and what do you do with ones that fail?</li><li>Who fixes small repairs like loose buttons or a split seam on a uniform?</li></ul>"
             "<p>Be wary of anyone who promises every stain will come out. Some will not, and an honest laundry tells you so up front. At Dima Laundry, grease and food stains on restaurant linen are pre-treated before washing, oil and product stains are treated first on salon and spa towels, and items are quality checked before they return. Heavy hair dye may leave light marks, which is why many salons use dark towels for colour work. Uniform customers can have basic repairs done through our alterations team.</p>"
             "<p>It also helps to agree with your laundry, in writing, what counts as a reject: a stain, a tear, a thin patch. That stops arguments later and keeps worn items out of circulation.</p>"],
            ["Pricing and invoicing",
             "<p>Commercial laundry is not priced the same way for every business, so comparing two quotes line by line can be misleading. Ask each laundry:</p>"
             "<ul><li>Do you price per kg, per piece or per set, and why that method for us?</li><li>What is included: collection, delivery, stain treatment, pressing, folding, packing?</li><li>How often will we be invoiced, and does the invoice match the counts?</li><li>Can invoices be split per unit, per building or per department if we need that?</li></ul>"
             "<p>Dima Laundry quotes hotel laundry per kg or per piece, based on volume and service level, and holiday home laundry per set or per kg, based on the number of units and turnovers. Commercial customers receive a monthly invoice, and holiday home operators can be invoiced per unit or per building. We do not publish fixed commercial rates because the right price depends on how your business runs, so ask the commercial team for a quote based on your real volumes.</p>"],
            ["Next step: get a quote that fits your business",
             "<p>Before you speak to any laundry, gather three things: what you need cleaned (linen, towels, uniforms, table linen, guest laundry), a typical week's volume, and how often you want collections. With that, you can compare quotes on equal terms and see quickly which partner fits.</p>"
             "<p>Dima Laundry handles commercial laundry for hotels, holiday homes, restaurants, salons, spas, gyms, clinics and corporate uniform programmes. Commercial accounts are managed from the Al Quoz head office. Request a commercial quote on the <a href='/business/hotels'>hotel laundry page</a> or the page for your industry on <a href='/business'>commercial laundry</a>, or call or WhatsApp the commercial team on +971 56 998 4493.</p>"],
        ],
        "faqs": [
            ["What should I ask a commercial laundry before signing?",
             "Ask where items are cleaned, how collections are scheduled, whether items are counted both ways, how uniforms are tagged and sorted, how stains are treated, how pricing is quoted and how you are invoiced."],
            ["Does Dima Laundry clean commercial laundry in its own facility?",
             "Yes. Dima Laundry cleans commercial work in its own Al Quoz centres, which are open 24 hours. Al Quoz Facility 3 handles linen, towels, uniforms, carpets and guest laundry."],
            ["How is commercial laundry priced in Dubai?",
             "It depends on the business. Dima Laundry quotes hotels per kg or per piece and holiday homes per set or per kg, based on volume. Call or WhatsApp the commercial team on +971 56 998 4493 for a quote."],
            ["Which businesses does Dima Laundry work with?",
             "Hotels and serviced apartments, holiday homes and Airbnb hosts, restaurants and cafes, salons, spas and gyms, clinics, and companies with staff uniform programmes."],
        ],
        "links": [
            ["Commercial laundry", "/business"],
            ["Hotel laundry", "/business/hotels"],
            ["Corporate uniform laundry", "/business/corporate-uniforms"],
            ["Al Quoz head office", "/branches/al-quoz-head-office"],
        ],
    },
]
