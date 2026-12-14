"""Blog drafts waiting for review. Same fields as POSTS in blog_posts.py, plus "date" (YYYY-MM-DD).

Drafts build at /preview/<slug>: noindex, not in the sitemap, blog list, footer or llms.txt.
To publish: move the dict to the TOP of POSTS in blog_posts.py (newest first) and remove it here.
"""

DRAFTS = [
    {
        "slug": "restaurant-laundry-dubai",
        "short": "Restaurant laundry",
        "date": "2026-12-14",
        "title": "Restaurant Laundry in Dubai: Chef Whites, Table Linen and Turnaround",
        "desc": "A practical guide for Dubai restaurant and cafe managers: keeping chef whites and table linen clean, how much stock to hold, and what to ask a commercial laundry.",
        "h1": "Restaurant Laundry in Dubai: Chef Whites, Table Linen and Turnaround",
        "answer": "Dubai restaurants keep linen and chef whites under control by holding enough stock to cover the gap between collections, separating heavily soiled kitchen items from front of house linen, and treating grease before it sets. Dima Laundry collects chef whites, aprons, tablecloths, napkins and kitchen towels on a schedule and pre-treats grease and food stains before washing.",
        "sections": [
            [
                "The problem every kitchen runs into",
                "<p>Most restaurant laundry problems show up at the worst moment: in the middle of a busy service.</p>"
                "<ul><li><strong>Linen runs short.</strong> Napkins and tablecloths run out on a Friday night because the last batch has not come back yet.</li>"
                "<li><strong>Chef whites look tired.</strong> Jackets go grey or keep a yellow tint around the collar and cuffs, and the kitchen team stops looking the part.</li>"
                "<li><strong>Stains reach the table.</strong> A napkin with a faint curry or oil mark goes out to a guest, and they notice.</li>"
                "<li><strong>Nobody owns it.</strong> Laundry sits between the kitchen, the floor manager and whoever signs the invoice, so small problems repeat.</li></ul>"
                "<p>None of this needs a big fix. It needs a simple system: the right stock levels, clean separation of items, a fixed collection day and a laundry that treats kitchen stains properly.</p>"
            ],
            [
                "Hygiene: what to check in your own kitchen",
                "<p>A laundry can only return what it receives in a clean, usable state. A lot of hygiene depends on what happens before items leave your premises.</p>"
                "<ul><li><strong>Separate kitchen and front of house.</strong> Keep chef whites, aprons and kitchen towels in different bags from tablecloths and napkins. Kitchen items carry heavy grease and food waste that you do not want mixed with guest-facing linen.</li>"
                "<li><strong>Do not leave wet linen sitting.</strong> Damp napkins and towels left in a closed bag overnight in a warm back room start to smell, and the smell is hard to remove. Use bags that let air through and get soiled linen out of the kitchen at the end of each shift.</li>"
                "<li><strong>Scrape, do not rinse.</strong> Shake crumbs and food off napkins and tablecloths before bagging. Rinsing them in a sink just spreads grease and leaves them wet.</li>"
                "<li><strong>Change aprons and cloths often.</strong> A kitchen towel used to wipe a station for a whole shift ends up spreading more than it cleans. Plan for several per cook per shift.</li>"
                "<li><strong>Store clean stock properly.</strong> Keep returned linen covered, off the floor and away from the kitchen pass, so it is still clean when it reaches the table.</li></ul>"
                "<p>Your own food safety plan sets the rules for your kitchen. Make sure your laundry routine matches it, and share it with your laundry partner so both sides work to the same standard.</p>"
            ],
            [
                "Getting grease and food stains out",
                "<p>Kitchen grease is the hardest part of restaurant laundry. Oil, butter, turmeric, tomato and curry all behave differently, and a normal wash on its own rarely shifts them.</p>"
                "<ul><li><strong>Grease needs treating before the wash.</strong> If greasy whites go straight into a hot wash, the stain can set and turn into a permanent yellow mark.</li>"
                "<li><strong>Time matters.</strong> The longer a stained jacket or napkin sits, the harder it is to clean. Regular collections help more than any detergent.</li>"
                "<li><strong>Check before it goes back on the floor.</strong> A napkin that still has a mark should be pulled aside, not folded back into stock.</li></ul>"
                "<p>Dima Laundry pre-treats grease and food stains on every restaurant item before washing, then presses or folds them to your standard. Chef jackets and trousers, aprons, tablecloths, runners, napkins and kitchen towels are all handled in Dima's own Al Quoz centres, which run 24 hours.</p>"
            ],
            [
                "Planning stock and turnaround",
                "<p>Running short of linen is almost always a stock problem, not a laundry problem. You need enough items to cover what is in use, what is dirty and waiting for collection, and what is at the laundry being cleaned.</p>"
                "<p>A simple way to work out your own numbers:</p>"
                "<ul><li><strong>Count a normal week.</strong> Note how many napkins, tablecloths, aprons and kitchen towels you go through on a quiet day and a busy day.</li>"
                "<li><strong>Match it to your collection days.</strong> If your linen is collected on set days, you need enough clean stock to get from one return to the next, including your busiest service.</li>"
                "<li><strong>Add a buffer.</strong> Keep extra for private events, Ramadan iftars, festive season bookings and the occasional item that gets damaged or goes missing.</li>"
                "<li><strong>Chef whites per person.</strong> Each cook needs enough jackets and trousers to change every shift, plus spares for the days between collections.</li></ul>"
                "<p>Once you know your numbers, agree a fixed collection schedule with your laundry and stick to it. Restaurants that ask for collections only when they run out are the ones that run out most often.</p>"
            ],
            [
                "What to ask a commercial laundry before you start",
                "<p>Whether you run one cafe or a group of restaurants, ask these questions before you sign up:</p>"
                "<ul><li>Do you clean everything in your own facility, or send it out to someone else?</li>"
                "<li>How do you treat kitchen grease and food stains?</li>"
                "<li>Can you press chef jackets and fold linen to our standard?</li>"
                "<li>What collection days can you offer our area, and how do we add an extra pickup before a big event?</li>"
                "<li>How do we count items when they leave and when they come back?</li>"
                "<li>How is pricing worked out for our items, and how is it invoiced?</li>"
                "<li>Who is our day to day contact if something is late or missing?</li></ul>"
                "<p>At Dima Laundry, restaurant laundry runs on scheduled collections with one monthly invoice. Commercial pricing depends on your items and volume, so the team quotes per kg or per piece once they know what you need. The head office in Al Quoz handles management and commercial accounts.</p>"
            ],
            [
                "Next step: get a quote for your restaurant",
                "<p>Write down what you send out in a normal week (chef whites, aprons, tablecloths, napkins and kitchen towels) and how often you would like collections. That is all the commercial team needs to prepare a quote.</p>"
                "<p>Request a commercial quote on the <a href='/business/restaurants'>restaurant laundry page</a>, or call or WhatsApp the commercial team on +971 56 998 4493. If you also run a hotel restaurant or serviced apartments, see <a href='/business'>all commercial laundry services</a>.</p>"
            ],
        ],
        "faqs": [
            ("Do you collect laundry from restaurants and cafes in Dubai?", "Yes. Dima Laundry collects chef whites, aprons, tablecloths, napkins and kitchen towels from Dubai restaurants, cafes and caterers on scheduled collections."),
            ("Can you remove kitchen grease from chef whites?", "Dima Laundry pre-treats grease and food stains on every item before washing. Stains come out best when items are collected regularly and not left to sit."),
            ("How is restaurant laundry priced?", "Commercial laundry at Dima is quoted per kg or per piece depending on your items and volume. Call or WhatsApp the commercial team on +971 56 998 4493 for a quote."),
            ("How much linen stock should a restaurant keep?", "Enough to cover items in use, items waiting for collection and items at the laundry, plus a buffer for busy services and events. Count a normal week and plan from there."),
        ],
        "links": [
            ("Restaurant laundry", "/business/restaurants"),
            ("Commercial laundry", "/business"),
            ("Hotel laundry outsourcing", "/blog/hotel-laundry-outsourcing-dubai"),
            ("Al Quoz head office", "/branches/al-quoz-head-office"),
        ],
    },
]
