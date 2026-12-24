"""Blog drafts waiting for review. Same fields as POSTS in blog_posts.py, plus "date" (YYYY-MM-DD).

Drafts build at /preview/<slug>: noindex, not in the sitemap, blog list, footer or llms.txt.
To publish: move the dict to the TOP of POSTS in blog_posts.py (newest first) and remove it here.
"""

DRAFTS = [
{'slug': 'move-out-cleaning-curtains-carpets-sofas-dubai',
 'short': 'Move out fabric cleaning',
 'date': '2026-12-24',
 'title': 'Moving Out in Dubai: Getting Curtains, Carpets and Sofas Cleaned for Handover',
 'desc': 'Moving out of a Dubai apartment or villa? How to plan curtain, carpet, sofa and mattress cleaning before '
         'handover, what it costs per square metre or per seat, and how much time to leave.',
 'h1': 'Moving Out in Dubai: Getting Curtains, Carpets and Sofas Cleaned for Handover',
 'answer': 'Book soft furnishing cleaning about a week before your handover date. Curtains are priced per square '
           'metre and cleaned at the centre or on site, carpets and rugs are collected and fully dried before '
           'return, and sofas and mattresses are shampooed at your home by appointment. Dima Laundry handles all '
           'three, from AED 8 per square metre for curtains cleaned on site.',
 'sections': [['Start with what you are handing back',
               '<p>Before you book anything, work out which fabrics are yours and which belong to the unit. In '
               'Dubai rentals this varies a lot from one property to the next:</p><ul><li><strong>Curtains and '
               'blinds.</strong> Many apartments come with curtains already fitted, especially blackout curtains in '
               'bedrooms. If they were there when you moved in, they usually go back with the unit.</li>'
               '<li><strong>Carpets and rugs.</strong> Fitted carpet is part of the unit. Loose rugs are normally '
               'yours, but you may still want them cleaned before they go into a new home.</li><li><strong>Sofas '
               'and mattresses.</strong> In a furnished unit these belong to the landlord, and stains or odours show '
               'up quickly at an inspection.</li></ul><p>Pull out your tenancy contract and the move in inspection '
               'report or photos if you have them. They show the condition items were in when you arrived, which is '
               'the standard you are working back to. If anything is unclear, ask your landlord or agent what they '
               'expect before you spend money.</p>'],
              ['Curtains: take them down or clean them on site',
               '<p>Curtains collect dust, sand and humidity all year in Dubai, and they are one of the first things '
               'an inspector looks at in a bright room. You have two options:</p><ul><li><strong>Cleaned at the '
               'centre.</strong> The curtains are taken down and cleaned at the Al Quoz centres. This takes a few '
               'days, so plan for the windows to be bare for a while.</li><li><strong>Cleaned on site.</strong> '
               'Booked by appointment and charged at a lower rate per square metre. Useful when you are short on time '
               'or do not want to take heavy curtains down yourself.</li></ul><p>Dima Laundry prices curtains per '
               'square metre:</p><ul><li>Chiffon or sheer: AED 12 at the centre, AED 8 on site</li><li>Standard '
               'lined: AED 15 at the centre, AED 12 on site</li><li>Blackout: AED 20 at the centre, AED 15 on '
               'site</li></ul><p>As a rough example, a blackout curtain 2.5 metres wide and 2.6 metres long is about '
               '6.5 square metres, so around AED 130 at the centre or AED 97.50 on site. Measure each panel and '
               'multiply before you book, so the total does not surprise you.</p><p>If the curtain tape has torn or '
               'the hooks have pulled through, ask for curtain tape fitting at the same time. Fixing tape on '
               'curtains is AED 50, plus AED 20 per metre of tape. Every curtain has its fabric and lining checked '
               'before cleaning.</p>'],
              ['Carpets and rugs: allow time to dry',
               '<p>Sand works its way deep into carpet pile, and a rug that looks fine from standing height often '
               'shows a dark line along the walkway once the furniture is gone. Rugs are collected, dusted to get the '
               'sand out, deep washed and stain treated, then fully dried before delivery.</p><p>Carpet cleaning at '
               'Dima Laundry is priced per square metre:</p><ul><li>Machine made carpets and rugs: AED 30</li>'
               '<li>Handmade rugs: AED 40</li><li>Wool rugs: AED 40</li><li>Leather rugs: AED 50</li></ul><p>A '
               'standard 2 by 3 metre machine made rug is 6 square metres, so AED 180. Drying is the part that takes '
               'time, and carpets cannot be rushed on express service. The team confirms the return date when they '
               'collect, so tell them your handover date at that point.</p><p>If the rug is going with you to a new '
               'home, ask the team about delivering it to the new address when you book.</p>'],
              ['Sofas and mattresses: on site, by appointment',
               '<p>Furniture does not need to leave the apartment. Sofas are shampooed at your home and stains are '
               'pre-treated first. Removable covers can go to the centre instead.</p><ul><li>Sofa shampooing: AED '
               '70 per seat</li><li>Removable sofa covers: AED 30 small, AED 40 medium, AED 50 big</li><li>Mattress '
               'cleaning on site: AED 200 single, AED 250 queen, AED 300 king</li></ul><p>So a three seater sofa '
               'is AED 210 to shampoo, and a furnished two bedroom flat with a queen and a single mattress adds AED '
               '450. Slots are booked by appointment, so message the team on WhatsApp for the next available time '
               'rather than leaving it to the last day.</p><p>Do the sofa and mattress cleaning after the heavy '
               'packing is finished, when nobody needs to sit or sleep on them for a few hours, and keep windows or '
               'air conditioning running so they dry properly.</p>'],
              ['A simple move out timeline',
               '<p>Most of the stress at handover comes from booking everything in the last two days. A rough '
               'order that works for most flats and villas:</p><ul><li><strong>About a week before:</strong> '
               'measure curtains and rugs, check your inspection report and book collection for curtains and rugs '
               'going to the centre.</li><li><strong>A few days before:</strong> book on site sofa, mattress or '
               'curtain cleaning for the last days before handover, once packing is mostly done.</li><li><strong>'
               'Moving day:</strong> check returned curtains and rugs, rehang curtains and leave everything dry and '
               'aired.</li><li><strong>Handover:</strong> walk through with your landlord or agent and compare '
               'against the move in photos.</li></ul><p>Remember that express service does not cover carpets or '
               'curtains, so the timeline matters more than for clothes. If your handover date moves, tell the team '
               'straight away.</p>'],
              ['How to book',
               '<p>Mention everything in one message, curtains, rugs, sofas and mattresses, so the team can plan '
               'collection and on site visits together. Book on WhatsApp on +971 50 639 8093, call 800 DIMA (3462) or use '
               'the Dima app. Tell the team:</p><ul><li>Your area and building</li><li>Your handover date</li>'
               '<li>Rough sizes of curtains and rugs, and whether curtains are chiffon, standard or blackout</li>'
               '<li>The number of sofa seats and mattress sizes</li><li>Whether anything should be delivered to a new '
               'address</li></ul><p>For anything not covered here, such as unusual fabrics or very large rugs, ask '
               'the team before booking. Full prices are on the <a href=\'/prices\'>price list</a>, and there is '
               'more detail on <a href=\'/services/curtain-cleaning\'>curtain cleaning</a>, <a '
               'href=\'/services/carpet-cleaning\'>carpet cleaning</a> and <a '
               'href=\'/services/sofa-cleaning\'>sofa and mattress cleaning</a>.</p>']],
 'faqs': [['How long before handover should I book curtain and carpet cleaning?',
           'About a week is a sensible buffer. Curtains cleaned at the centre take a few days, and rugs need time to '
           'dry fully, so the team confirms the return date when collecting. On site cleaning is booked by '
           'appointment.'],
          ['Can curtains be cleaned without taking them down?',
           'Yes. Dima Laundry cleans curtains on site by appointment, at AED 8, AED 12 or AED 15 per square metre for '
           'chiffon, standard and blackout curtains.'],
          ['Can I get carpets or curtains cleaned on express?',
           'No. Carpets and curtains need standard turnaround and cannot be rushed safely, which is why it helps to '
           'book early when you are moving out.'],
          ['How much does it cost to shampoo a sofa in Dubai?',
           'Dima Laundry shampoos sofas at your home for AED 70 per seat. Removable sofa covers are AED 30 to AED 50 '
           'depending on size.'],
          ['Can my rug be delivered to my new home?',
           'Ask the team when you book. Dima Laundry picks up and delivers across Dubai, so give them the new '
           'address and they will confirm the arrangements.']],
 'links': [('Curtain cleaning', '/services/curtain-cleaning'),
           ('Carpet and rug cleaning', '/services/carpet-cleaning'),
           ('Sofa and mattress cleaning', '/services/sofa-cleaning'),
           ('Full price list', '/prices')]},
]
