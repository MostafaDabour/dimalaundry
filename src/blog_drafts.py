"""Blog drafts waiting for review. Same fields as POSTS in blog_posts.py, plus "date" (YYYY-MM-DD).

Drafts build at /preview/<slug>: noindex, not in the sitemap, blog list, footer or llms.txt.
To publish: move the dict to the TOP of POSTS in blog_posts.py (newest first) and remove it here.
"""

DRAFTS = [
{'slug': 'hotel-linen-cost-dubai',
 'short': 'Cutting hotel linen costs',
 'date': '2026-12-21',
 'title': 'How Hotels Cut Linen Costs Without Lowering Standards',
 'desc': 'A practical guide for Dubai hotel and serviced apartment managers: where linen money really goes, how to '
         'control stock, losses and damage, and what to agree with a commercial laundry.',
 'h1': 'How Hotels Cut Linen Costs Without Lowering Standards',
 'answer': 'Hotels cut linen costs by controlling what they lose, not by buying cheaper sheets or washing less. '
           'Set stock levels per room, count every item out and back, stop towels being used as cleaning rags, '
           'treat stains before they set and keep collections on a fixed schedule. Dima Laundry supports this with '
           'scheduled collections, recorded counts and one monthly invoice.',
 'sections': [['Where linen money really goes',
               '<p>When a hotel looks at its linen spend, the laundry invoice is the number everyone sees. It is '
               'rarely the whole story. Most of the avoidable cost sits in places that never appear on one '
               'line:</p><ul><li><strong>Replacement stock.</strong> Sheets and towels that go missing, get torn or '
               'are stained beyond use have to be bought again.</li><li><strong>Emergency buying.</strong> When '
               'housekeeping runs short before a full house, someone buys linen in a hurry, often at a worse price '
               'and in a slightly different shade.</li><li><strong>Rewash.</strong> Items that come back and are '
               'rejected by housekeeping go round the cycle twice.</li><li><strong>Staff time.</strong> Room '
               'attendants waiting for linen, supervisors chasing missing bags and managers checking invoices by '
               'hand all cost money.</li><li><strong>Guest complaints.</strong> One stained pillow case or thin '
               'towel can cost more in a room move or a poor review than a month of careful '
               'handling.</li></ul><p>Cutting the laundry rate alone does not touch any of these. Cutting the waste '
               'does, and it usually improves standards at the same time.</p>'],
              ['Get the stock level right',
               '<p>Too little linen and you run short. Too much and money sits on shelves while items age in '
               'storage. The right level depends on how your linen moves, not on a fixed rule.</p><p>For each item '
               'type (sheets, duvet covers, pillow cases, bath towels, hand towels, bath mats, robes, pool towels), '
               'work out how many you need to cover:</p><ul><li><strong>In the rooms.</strong> What is on the beds '
               'and in the bathrooms right now.</li><li><strong>Soiled and waiting.</strong> What has been stripped '
               'and is waiting for the next collection.</li><li><strong>At the laundry.</strong> What is being '
               'cleaned between collection and return.</li><li><strong>On the shelf.</strong> A clean reserve for '
               'high occupancy, late returns and items pulled for damage.</li></ul><p>Base the numbers on your real '
               'occupancy, including peak periods such as the winter season, major events and Eid holidays, then '
               'review them every few months. A fixed collection schedule makes this far easier, because you know '
               'exactly how long each item is away.</p>'],
              ['Stop losses before they happen',
               '<p>Missing linen is one of the biggest hidden costs in any hotel. Very little of it is '
               'theft. Most of it is simply not tracked.</p><ul><li><strong>Count every item, both ways.</strong> '
               'Record what leaves at each collection and what comes back at each return, by item type. Without '
               'counts on both sides, nobody can say where a shortage started.</li><li><strong>Check counts on the '
               'day.</strong> A difference found the same day is easy to trace. A difference found at the end of the '
               'month is an argument.</li><li><strong>Keep linen in controlled areas.</strong> Soiled linen rooms '
               'and clean stores should not be open shelves in a corridor.</li><li><strong>Watch where linen ends '
               'up.</strong> Pool towels left on loungers, robes packed in guest luggage and towels taken to staff '
               'accommodation all add up. Clear signage and a simple sign-out for pool towels help.</li><li><strong>'
               'Review monthly.</strong> Compare counts, replacement purchases and occupancy together, so you can see '
               'whether losses are going up or down.</li></ul><p>Dima Laundry records counts for every hotel '
               'collection, so your housekeeping team has a written record to check against.</p>'],
              ['Reduce damage and rewash',
               '<p>Linen wears out faster through misuse than through washing. A few house rules protect stock and '
               'keep quality up:</p><ul><li><strong>Towels are not rags.</strong> Room attendants and kitchen staff '
               'using guest towels to wipe spills, shoes or make-up do more damage than any wash cycle. Give them '
               'proper cleaning cloths.</li><li><strong>Separate heavy soil.</strong> Bag linen with blood, make-up, '
               'self tanning lotion, food or oil separately and flag it, so it can be treated before it is washed '
               'with everything else.</li><li><strong>Do not leave wet linen sitting.</strong> Damp towels left in a '
               'closed bag in a warm service room start to smell and can mark. Get them to the soiled linen room '
               'quickly.</li><li><strong>Keep F&amp;B linen apart.</strong> Restaurant tablecloths and napkins '
               'carry grease and food waste, so send them in their own bags.</li><li><strong>Agree what a reject '
               'is.</strong> Decide with your laundry what counts as unusable: a stain, a tear, a thin patch. Pull '
               'rejects aside instead of folding them back into stock.</li></ul><p>Dima Laundry quality checks '
               'items before they return, and cleans everything in its own Al Quoz centres, which run 24 hours. The '
               'Al Quoz Facility 3 centre handles linen, towels, uniforms, carpets and guest laundry.</p>'],
              ['Simplify the laundry side',
               '<p>A lot of cost comes from running laundry in pieces: one supplier for room linen, another for '
               'uniforms, a third for guest dry cleaning, each with its own schedule and invoice. Bringing it '
               'together saves management time and makes counts easier to follow.</p><p>Dima Laundry handles hotel '
               'and serviced apartment work in one arrangement:</p><ul><li>Bed sheets, duvet covers and pillow '
               'cases</li><li>Bath, pool and spa towels and bathrobes</li><li>Restaurant table linen and '
               'napkins</li><li>Guest laundry and dry cleaning</li><li>Staff uniforms for every '
               'department</li></ul><p>Collections run on a fixed schedule and everything is billed on one monthly '
               'invoice. Hotel laundry is quoted per kg or per piece, based on your volume and the service level '
               'you need, so the price reflects how your property actually runs. Before you ask for a quote, it '
               'helps to read <a href=\'/blog/hotel-laundry-outsourcing-dubai\'>what to ask before outsourcing '
               'hotel laundry</a>.</p>'],
              ['Next step: get a quote for your property',
               '<p>Pull together three things: your number of rooms or units, a typical week of linen and uniform '
               'volume, and how often you would like collections. That is enough for the commercial team to '
               'prepare a quote.</p><p>Request a commercial quote on the <a href=\'/business/hotels\'>hotel '
               'laundry page</a>, or call or WhatsApp the commercial team on +971 56 998 4493. Commercial accounts '
               'are managed from the Al Quoz head office. For restaurants, spas, clinics and uniform programmes, see '
               '<a href=\'/business\'>all commercial laundry services</a>.</p>']],
 'faqs': [['How can a hotel reduce linen costs?',
           'Control losses and damage first. Set stock levels per room, count items out and back at every '
           'collection, keep towels out of cleaning work, treat stains before washing and keep collections on a '
           'fixed schedule.'],
          ['How is hotel laundry priced at Dima Laundry?',
           'Dima Laundry quotes hotel laundry per kg or per piece, based on volume and service level. Call or '
           'WhatsApp the commercial team on +971 56 998 4493 for a quote.'],
          ['Does Dima Laundry count hotel linen?',
           'Yes. Counts are recorded for every collection, and items are quality checked before they are '
           'returned.'],
          ['Can one laundry handle linen, uniforms and guest laundry?',
           'Yes. Dima Laundry handles bed linen, towels, restaurant linen, guest laundry and staff uniforms for '
           'Dubai hotels, with one monthly invoice.']],
 'links': [['Hotel laundry', '/business/hotels'],
           ['Commercial laundry', '/business'],
           ['Hotel laundry outsourcing', '/blog/hotel-laundry-outsourcing-dubai'],
           ['Al Quoz head office', '/branches/al-quoz-head-office']]},
]
