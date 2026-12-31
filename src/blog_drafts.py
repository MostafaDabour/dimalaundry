"""Blog drafts waiting for review. Same fields as POSTS in blog_posts.py, plus "date" (YYYY-MM-DD).

Drafts build at /preview/<slug>: noindex, not in the sitemap, blog list, footer or llms.txt.
To publish: move the dict to the TOP of POSTS in blog_posts.py (newest first) and remove it here.
"""

DRAFTS = [
{
 "slug": "mattress-cleaning-dubai",
 "short": "Mattress cleaning",
 "date": "2026-12-31",
 "title": "Mattress Cleaning in Dubai: Dust Mites, Stains and Odours",
 "desc": "Why mattresses in Dubai need cleaning, how to deal with dust mites, stains and odours, what you can do at home and what on-site mattress cleaning costs at Dima Laundry.",
 "h1": "Mattress Cleaning in Dubai: Dust Mites, Stains and Odours",
 "answer": "A mattress collects sweat, skin flakes, dust and spills that sheets and covers never fully stop, and in Dubai the warm nights make this build up faster. Vacuum it and air it regularly, use a washable protector, and have it deep cleaned when stains or smells appear. Dima Laundry cleans mattresses at your home from AED 200.",
 "sections": [
  ("What builds up inside a mattress",
   "<p>You wash your sheets every week, but the mattress underneath stays on the bed for years. Every night it takes in a little of what passes through the sheet:</p>"
   "<ul><li><strong>Sweat.</strong> Even with the air conditioning on, you sweat in your sleep, and moisture soaks down through the sheet and protector.</li>"
   "<li><strong>Skin flakes and hair.</strong> These settle into the top layer and the seams, and they are what dust mites feed on.</li>"
   "<li><strong>Dust and sand.</strong> Dubai dust gets into every bedroom, and a mattress holds on to it.</li>"
   "<li><strong>Spills and accidents.</strong> Tea in bed, a child's accident, a nosebleed or a pet that sleeps on the covers.</li></ul>"
   "<p>None of this shows on day one. It shows months later as yellow patches, a stale smell when you change the sheets, or sneezing first thing in the morning.</p>"),
  ("Dust mites: what they are and what helps",
   "<p>Dust mites are tiny creatures, too small to see, that live in bedding, mattresses, sofas and carpets. They feed on the skin flakes everyone sheds and they like warm, slightly damp places, which describes most beds. For many people they cause no problem at all. For people with dust allergies, their droppings can trigger sneezing, a blocked nose or itchy eyes, especially at night and on waking.</p>"
   "<p>You cannot make a mattress completely free of dust mites, but you can keep the numbers down:</p>"
   "<ul><li><strong>Wash sheets and pillow cases weekly.</strong> This removes the skin flakes before they reach the mattress.</li>"
   "<li><strong>Use a washable mattress protector</strong> and wash it regularly, not just when something is spilled.</li>"
   "<li><strong>Air the bed every morning.</strong> Pull the covers back for half an hour before making it, so the moisture from the night can escape.</li>"
   "<li><strong>Vacuum the mattress</strong> every month or two with an upholstery attachment, paying attention to seams and edges.</li>"
   "<li><strong>Clean duvets and pillows too.</strong> They sit right next to the mattress and collect the same things. Our guide on <a href='/blog/duvet-pillow-cleaning-dubai'>duvet and pillow cleaning</a> covers how often.</li></ul>"
   "<p>If anyone in the home has allergies, lean towards doing these more often, and speak to a doctor about the allergy itself.</p>"),
  ("Stains and odours: what to do at home",
   "<p>The quicker you deal with a spill, the better the chance it comes out. A few rules for home:</p>"
   "<ol><li><strong>Blot, do not rub.</strong> Press a clean, dry towel on the spot to soak up as much liquid as you can. Rubbing pushes it deeper and spreads it.</li>"
   "<li><strong>Use as little water as possible.</strong> A mattress is thick and slow to dry. Water that soaks into the foam or fibre can leave a ring and a musty smell.</li>"
   "<li><strong>Test anything on a hidden spot first.</strong> Some cleaners lighten or mark mattress fabric.</li>"
   "<li><strong>Let it dry fully before you make the bed.</strong> Leave the covers off, run the air conditioning or a fan, and do not put a damp mattress back under sheets.</li></ol>"
   "<p>Smells are harder. A stale smell usually means sweat and moisture deep in the mattress, not just on the surface. Airing helps, and sprinkling baking soda over the mattress for a few hours before vacuuming it off can freshen it a little. But if the smell comes back each time you change the sheets, or the stain has gone yellow or brown, home methods have usually done what they can.</p>"
   "<p>Old urine and blood stains are the most common reason people call for a deep clean. They are worth pointing out when you book so they can be looked at first.</p>"),
  ("When to call in a professional",
   "<p>There is no fixed rule, but these are good moments to book a mattress clean:</p>"
   "<ul><li>Stains have dried in and home cleaning has not shifted them</li>"
   "<li>The mattress smells stale even with fresh sheets</li>"
   "<li>Someone in the home has been ill</li>"
   "<li>You have moved into a furnished flat and want a fresh start</li>"
   "<li>You are moving out of a furnished flat and the landlord will inspect the bedrooms</li>"
   "<li>A child or pet has had accidents on the bed</li>"
   "<li>A guest bed has been used and you want it ready for the next visitor</li></ul>"
   "<p>If you are preparing for a handover, our guide to <a href='/blog/move-out-cleaning-curtains-carpets-sofas-dubai'>move out cleaning for curtains, carpets and sofas</a> shows how to plan the mattress alongside everything else.</p>"),
  ("How on-site mattress cleaning works at Dima",
   "<p>A mattress is too big for a machine and too awkward to carry through a tower lobby, so Dima Laundry cleans it at your home. On-site cleaning is booked by appointment, and stains are pre-treated before the main clean.</p>"
   "<p>Prices are fixed by mattress size:</p>"
   "<ul><li>Single mattress: AED 200</li>"
   "<li>Queen mattress: AED 250</li>"
   "<li>King mattress: AED 300</li></ul>"
   "<p>As an example, a flat with a queen bed in the main bedroom and two singles in the children's room comes to AED 650. If the sofa needs it too, it can be shampooed in the same visit at AED 70 per seat, so a three seater adds AED 210. Details are on the <a href='/services/sofa-cleaning'>sofa and mattress cleaning page</a>.</p>"
   "<p>Your bedding can go to the centre at the same time, so the whole bed is fresh at once. Standard prices include AED 35 for a bed protector, AED 60 for a duvet, AED 20 for a pillow and AED 20 for a bed sheet. The full list is on the <a href='/prices'>prices page</a>.</p>"
   "<p>To book, message the team on WhatsApp on +971 50 639 8093 for the next available slot, or call 800 DIMA (3462). Tell them the number and size of mattresses, any stains you want looked at, and which area of Dubai you are in. Ask the team how long to leave the mattress before making the bed, so you can plan the day.</p>"),
 ],
 "faqs": [
  ("How much is mattress cleaning in Dubai?",
   "Dima Laundry cleans mattresses at your home for AED 200 for a single, AED 250 for a queen and AED 300 for a king."),
  ("Can mattress cleaning get rid of dust mites?",
   "No cleaning makes a mattress completely free of dust mites. A deep clean, a washable protector, weekly sheet changes, airing the bed and regular vacuuming together keep their numbers down."),
  ("How often should I clean my mattress?",
   "Vacuum it every month or two and wash the protector regularly. Book a deep clean when stains or smells appear, after illness, or when moving in or out of a furnished flat."),
  ("Do I need to take my mattress to the laundry?",
   "No. Dima Laundry cleans mattresses on site at your home by appointment. Message the team on WhatsApp on +971 50 639 8093 for the next available slot."),
 ],
 "links": [
  ("Sofa and mattress cleaning", "/services/sofa-cleaning"),
  ("Duvet and pillow cleaning", "/blog/duvet-pillow-cleaning-dubai"),
  ("Full price list", "/prices"),
  ("How often to wash bed linen and towels", "/blog/how-often-to-wash-bed-linen-and-towels"),
 ],
},
]
