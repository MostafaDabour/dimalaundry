"""Blog drafts waiting for review. Same fields as POSTS in blog_posts.py, plus "date" (YYYY-MM-DD).

Drafts build at /preview/<slug>: noindex, not in the sitemap, blog list, footer or llms.txt.
To publish: move the dict to the TOP of POSTS in blog_posts.py (newest first) and remove it here.
"""

DRAFTS = [
{
 "slug": "summer-laundry-tips-dubai",
 "short": "Summer laundry in Dubai",
 "date": "2026-11-30",
 "title": "Summer Laundry in Dubai: How to Deal with Sweat, Sand and Humidity",
 "desc": "Practical laundry tips for Dubai summer: washing sweaty gym and work clothes, getting sand out of beach towels, drying in humid apartments, and when to hand it over.",
 "h1": "Summer Laundry in Dubai: Sweat, Sand and Humidity",
 "answer": "In a Dubai summer, wash worn clothes within a day so sweat does not set, shake sand out of towels and swimwear outdoors before they reach the machine, and dry everything fully indoors with air flowing. Never leave damp laundry in the drum. Dima Laundry sorts, washes, presses and folds everyday laundry per item, from AED 14 a T-shirt.",
 "sections": [
  ("Why summer laundry is harder in Dubai",
   "<p>From around May to October, three things work against your clothes at the same time.</p>"
   "<ul><li><strong>Sweat.</strong> A walk from the car to the office or the school gate is enough to soak a shirt. Sweat, skin oils and deodorant sit in the fabric and turn into odour and yellow marks if they are not washed out soon.</li>"
   "<li><strong>Sand and dust.</strong> Fine sand gets into beach towels, swimwear, children's clothes and the pile of your carpets, and it keeps coming back into the wash.</li>"
   "<li><strong>Humidity.</strong> Coastal humidity makes clothes dry slowly. Damp laundry left in a basket or a machine starts to smell musty within hours.</li></ul>"
   "<p>On top of that, many apartment towers do not allow balcony drying, so a lot of Dubai laundry has to dry indoors. The habits below help with all three.</p>"),
  ("Sweaty work and gym clothes",
   "<p>Summer means more loads, because almost everything you wear outside is sweaty after one use.</p>"
   "<ul><li><strong>Wash after every wear.</strong> A shirt that looks clean has still picked up sweat at the collar and underarms. Do not put it back in the wardrobe.</li>"
   "<li><strong>Do not leave it in the gym bag.</strong> Take sportswear out as soon as you get home and hang it up to air if you cannot wash it straight away. A closed bag in a hot car is the fastest way to a smell that will not wash out.</li>"
   "<li><strong>Pre-treat collars and underarms.</strong> Rub a little liquid detergent into those areas before each wash. It stops the grey ring and the yellow patch from building up.</li>"
   "<li><strong>Turn sportswear inside out.</strong> The sweat is on the inside, so that is the side that needs the most contact with the water.</li>"
   "<li><strong>Go easy on fabric softener with gym kit.</strong> It can coat technical fabrics and trap odour. Follow the care label.</li></ul>"
   "<p>For marks that have already turned yellow, see our guide to <a href='/blog/sweat-stains-white-shirts'>removing sweat stains from white shirts</a>.</p>"),
  ("Sand in towels, swimwear and kids' clothes",
   "<p>Beach days, desert trips and the park all bring sand home. Most of it should never reach your washing machine.</p>"
   "<ol><li><strong>Shake everything outside first.</strong> Shake towels, swimwear and children's clothes hard, outdoors or over the bath, before they go in the basket.</li>"
   "<li><strong>Let wet sand dry.</strong> Wet sand clings. Once a towel is dry, the sand falls out far more easily.</li>"
   "<li><strong>Rinse swimwear in cool fresh water.</strong> Do it as soon as you get home to wash out salt, chlorine and sand, then wash it as the label says.</li>"
   "<li><strong>Check pockets and turn-ups.</strong> Shorts and trouser hems hold a surprising amount of sand.</li>"
   "<li><strong>Do not overload the machine.</strong> Towels need room to move so the water can rinse sand out.</li></ol>"
   "<p>Sand that does get into the house ends up in rugs and curtains. Carpets are best cleaned every 6 to 12 months in Dubai, and more often in homes with children, pets or open balconies. Curtains need the same, because of dust and humidity. Dima Laundry dusts carpets to remove sand from deep in the pile before washing them. See <a href='/services/carpet-cleaning'>carpet and rug cleaning</a>.</p>"),
  ("Drying indoors when it is humid",
   "<p>Slow drying is what causes the musty smell. A few habits make a big difference:</p>"
   "<ul><li><strong>Unload straight away.</strong> Take laundry out of the machine as soon as the cycle ends. Damp clothes left in the drum go stale quickly.</li>"
   "<li><strong>Use the fastest safe spin.</strong> Less water in the fabric means less time drying.</li>"
   "<li><strong>Give it space and air.</strong> Hang clothes with gaps between them, near the air conditioning or a fan, not in a closed bathroom.</li>"
   "<li><strong>Make sure it is fully dry before you fold.</strong> Towels and thick cotton feel dry on the outside long before the inside is. Folding them damp is how cupboards start to smell.</li>"
   "<li><strong>Keep whites out of hours of strong sun.</strong> Where outdoor drying is allowed, Dubai summer sun is harsh enough to fade colours and yellow some fabrics. Shade is better.</li>"
   "<li><strong>Leave the machine door open.</strong> Let the drum and the seal dry out between loads.</li></ul>"),
  ("Bed linen and towels in summer",
   "<p>Even with the air conditioning on, you sweat at night, and towels get used more after the pool, the beach and the gym. Many households change sheets and towels more often in summer. Our guide on <a href='/blog/how-often-to-wash-bed-linen-and-towels'>how often to wash bed linen and towels</a> covers this in more detail.</p>"
   "<p>Duvets and pillows absorb sweat too. They do not need washing every week, but they do need a proper clean from time to time, and they are heavy and slow to dry in a home machine.</p>"),
  ("When it makes sense to hand it over",
   "<p>In summer the laundry simply never stops. If it is taking up your evenings, or you have nowhere to dry it, Dima Laundry can take the weekly load off your hands. Every order is sorted by colour and fabric, washed at the right temperature for each fabric, and never mixed with other customers' loads. You choose pressed or folded, and bed linen and towels come back fresh and folded.</p>"
   "<p>Prices are per item and the same at every branch. Some common summer items, cleaned and pressed:</p>"
   "<ul><li>T-shirt or shirt: AED 14</li>"
   "<li>Shorts: AED 12</li>"
   "<li>Track suit, 2 pieces: AED 30</li>"
   "<li>Bath towel: AED 10</li>"
   "<li>Beach towel: AED 12</li>"
   "<li>Bed sheet: AED 20</li>"
   "<li>Pillow case: AED 8</li>"
   "<li>Duvet: AED 60</li></ul>"
   "<p>You can set a fixed weekly pickup day and time and it simply happens every week, or drop off at any of the 8 branches, open 10am to 10pm daily. Book on WhatsApp on +971 50 639 8093, call 800 DIMA (3462), or use the Dima app. Express is available when you need something back quickly. Ask the team for today's cut-off time. See <a href='/services/wash-and-fold'>everyday laundry</a> or the <a href='/prices'>full price list</a>.</p>"),
 ],
 "faqs": [
  ("How do I stop clothes smelling musty in Dubai humidity?", "Take laundry out of the machine as soon as the cycle ends, use a high spin, and dry clothes indoors with space between them near a fan or air conditioning. Only fold or put them away once they are completely dry, including thick towels."),
  ("How do I get sand out of beach towels?", "Let the towel dry, then shake it hard outdoors before washing. Wash towels in a load that is not too full so the water can rinse the remaining sand out."),
  ("Should I wash gym clothes after every use?", "Yes, especially in summer. Take them out of your bag as soon as you get home, turn them inside out and wash them soon. Sweat left in sportswear causes odour that gets harder to remove."),
  ("Can Dima Laundry collect my laundry every week?", "Yes. Choose a fixed day and time and Dima Laundry collects every week. Everyday laundry is priced per item, for example AED 14 for a T-shirt and AED 10 for a bath towel."),
 ],
 "links": [("Everyday laundry", "/services/wash-and-fold"), ("Sweat stains on white shirts", "/blog/sweat-stains-white-shirts"), ("Carpet and rug cleaning", "/services/carpet-cleaning"), ("Full price list", "/prices")],
},
]
