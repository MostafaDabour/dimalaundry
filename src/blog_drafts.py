"""Blog drafts waiting for review. Same fields as POSTS in blog_posts.py, plus "date" (YYYY-MM-DD).

Drafts build at /preview/<slug>: noindex, not in the sitemap, blog list, footer or llms.txt.
To publish: move the dict to the TOP of POSTS in blog_posts.py (newest first) and remove it here.
"""

DRAFTS = [
{'slug': 'silk-cashmere-wool-care-dubai',
 'short': 'Silk, cashmere and wool care',
 'date': '2026-12-17',
 'title': 'How to Care for Silk, Cashmere and Wool in a Hot Climate',
 'desc': "How to wear, clean and store silk, cashmere and wool in Dubai's heat, what to avoid at home and what dry "
         'cleaning these fabrics costs at Dima Laundry.',
 'h1': 'How to Care for Silk, Cashmere and Wool in a Hot Climate',
 'answer': 'In Dubai, silk, cashmere and wool suffer more from sweat, deodorant and humidity than from wear. Air them '
           'after each use, treat marks early, never wring or tumble dry them, and store them clean, folded and dry. '
           'Dry clean anything labelled dry clean only. Dima Laundry dry cleans a delicate blouse from AED 25 and a '
           'sweater from AED 35.',
 'sections': [['Why fine fabrics have a hard time in Dubai',
               '<p>Silk, cashmere and wool are natural fibres. They feel good because they breathe, but that also '
               'means they soak up whatever your body and the city throw at them. In Dubai that is a '
               'lot:</p><ul><li><strong>Sweat.</strong> Even a short walk from the car park to the mall leaves '
               'moisture in the fabric. Sweat on silk can leave rings and yellow patches, and on wool it leaves a '
               'smell that builds up over time.</li><li><strong>Deodorant and perfume.</strong> Both are often applied '
               'straight before dressing. Perfume sprayed on silk can mark it, and deodorant leaves white or yellow '
               'residue under the arms.</li><li><strong>Hot outside, cold inside.</strong> Moving between 40 degree '
               'streets and air conditioned offices means you warm up and cool down all day, so the fabric gets damp '
               'and dries out again, over and over.</li><li><strong>Humidity.</strong> In the humid months, a wardrobe '
               'that is not aired can feel damp, and clothes put away slightly damp start to smell '
               'musty.</li><li><strong>Dust and sand.</strong> Fine dust settles into knitwear and dulls dark '
               'silk.</li></ul><p>None of this means you cannot wear these fabrics here. A cashmere jumper is ideal '
               'for a cold office or a winter evening in the desert, and silk is cool to wear in the heat. It just '
               'means care matters more than it would in a cooler city.</p>'],
              ['Silk: what to do and what to avoid',
               '<p>Silk is strong when dry and fragile when wet. Most damage happens in the wash, not on the '
               'body.</p><ul><li><strong>Dress last.</strong> Put on perfume, deodorant and hair products first and '
               'let them dry before you put silk on.</li><li><strong>Treat sweat early.</strong> Sweat marks on silk '
               'are much harder to remove once they have set in the heat. Do not leave a worn silk blouse in the '
               'laundry basket for a week.</li><li><strong>Do not rub a stain.</strong> Rubbing breaks the fibres and '
               'leaves a pale patch. Blot gently with a clean cloth and bring it in, pointing the stain out at drop '
               'off.</li><li><strong>Read the label.</strong> If it says dry clean only, believe it. Water can leave '
               'marks, change the colour or shrink the piece.</li><li><strong>Keep it out of the sun.</strong> Never '
               'dry silk on the balcony. Dubai sun fades colour and weakens the fibre.</li><li><strong>Iron on low, '
               'inside out.</strong> A hot iron can leave shiny marks or scorch the fabric. Steam from a distance is '
               'safer.</li></ul><p>If a silk label allows hand washing, use cool water and a gentle detergent made for '
               'delicates, do not soak it, and roll it in a towel to remove water instead of wringing it.</p>'],
              ['Cashmere and wool: what to do and what to avoid',
               '<p>Wool and cashmere do not need washing after every wear. Wool resists odour well, and washing too '
               'often is what wears it out. The bigger risks are heat and friction.</p><ul><li><strong>Air it between '
               'wears.</strong> Hang it in a cool room for a few hours before putting it away, so sweat and moisture '
               'can escape.</li><li><strong>Never use hot water or a tumble dryer.</strong> Heat combined with '
               'movement is what shrinks and felts wool. A jumper that shrinks this way does not go '
               'back.</li><li><strong>Do not hang knitwear.</strong> Hangers stretch shoulders and lengthen the body. '
               'Fold sweaters and cardigans.</li><li><strong>Deal with pilling gently.</strong> Small bobbles are '
               'normal on cashmere, especially under the arms. Remove them with a fabric comb, not '
               'scissors.</li><li><strong>Brush tailoring.</strong> A wool suit or coat benefits from a soft brush '
               'after wearing to lift dust before it settles in.</li></ul><p>Tailored wool, such as suits, blazers, '
               'coats and wool kanduras, should be dry cleaned. Dry cleaning uses no water, so wool and tailored '
               'garments keep their shape. For more on reading care symbols, see our guide on <a '
               "href='/blog/dry-cleaning-vs-washing-care-labels'>dry cleaning vs washing and care labels</a>.</p>"],
              ['Storing fine fabrics in a Dubai wardrobe',
               '<p>Many people only wear wool and cashmere for a few months a year, so most of their life is spent in '
               'a cupboard. How you store them decides how they look next winter.</p><ol><li><strong>Clean before you '
               'store.</strong> Sweat, body oils and food traces that are invisible now can turn into yellow marks '
               'over a summer. Moths and other pests are also drawn to dirty wool.</li><li><strong>Make sure it is '
               'completely dry.</strong> Never put anything away slightly damp, especially in the humid '
               'months.</li><li><strong>Use breathable storage.</strong> Cotton bags or boxes let air move. Sealed '
               'plastic can trap moisture.</li><li><strong>Fold knitwear, hang tailoring.</strong> Fold sweaters with '
               'tissue paper between them. Hang coats and suits on wide, shaped hangers.</li><li><strong>Keep the '
               'wardrobe cool and dark.</strong> Avoid cupboards on an outside wall that heat up in the afternoon '
               'sun.</li><li><strong>Check them now and then.</strong> Open the bags once or twice during the summer, '
               'air the clothes and look for any marks or damage.</li></ol>'],
              ['When to use a professional, and what it costs at Dima',
               '<p>Send fine fabrics to a professional when the label says dry clean only, when a stain has not come '
               'out, when the piece is structured or lined, or when it is simply too valuable to risk at home. At Dima '
               "Laundry, silk, wool, cashmere and linen are cleaned in Dima's own Al Quoz centres. Every garment is "
               'inspected and tagged at intake, the fabric and care label are checked before cleaning, stains are '
               'treated before the main clean, and delicate and designer pieces are handled by hand.</p><p>Prices are '
               'per item and the same at every branch. Clean and press, standard service:</p><ul><li>Blouse or top, '
               'delicate: AED 25</li><li>Sweater or pullover: AED 35</li><li>Jumper: AED 25</li><li>Scarf or shiela, '
               'wool: AED 18</li><li>Long dress: AED 40</li><li>Saree: AED 40</li><li>Suit, 2 piece: AED '
               '48</li><li>Over coat: AED 60, or AED 100 for a long coat</li><li>Kandura, wool: AED 30</li><li>Ghutra, '
               'wool: AED 15</li><li>Woollen blanket: AED 50</li></ul><p>Premium service gives each piece extra care '
               'and costs more, for example AED 35 for a delicate blouse, AED 45 for a sweater and AED 80 for a two '
               "piece suit. For anything not listed, see the <a href='/prices'>full price list</a> or ask the "
               'team.</p><p>To send items, book a pickup on WhatsApp on +971 50 639 8093, call 800 DIMA (3462) or use '
               'the Dima app, or drop off at any of the 8 branches, open 10am to 10pm daily. Point out any stains and '
               'tell the team if a piece is especially delicate or valuable. More details are on the <a '
               "href='/services/dry-cleaning'>dry cleaning page</a>.</p>"]],
 'faqs': [['Can I wash silk at home?',
           'Only if the care label allows it. Use cool water and a delicate detergent, do not soak or wring it, and '
           'dry it flat out of the sun. Anything labelled dry clean only should go to a dry cleaner.'],
          ['How often should I clean a cashmere sweater?',
           'Not after every wear. Air it between wears and clean it when it looks or smells worn, and always before '
           'storing it for the summer.'],
          ['Why did my wool jumper shrink?',
           'Wool shrinks and felts when heat and movement combine, usually from hot water or a tumble dryer. Once '
           'felted, it cannot be reversed.'],
          ['How much does Dima Laundry charge to dry clean a sweater?',
           'A sweater or pullover is AED 35 to clean and press at Dima Laundry, or AED 45 with premium service. Prices '
           'are the same at every branch.'],
          ['Does Dima Laundry clean silk and cashmere?',
           'Yes. Dima Laundry dry cleans silk, wool, cashmere and linen in its own Al Quoz centres, with delicate and '
           'designer pieces handled by hand.']],
 'links': [('Dry cleaning', '/services/dry-cleaning'),
           ('Full price list', '/prices'),
           ('Dry cleaning vs washing and care labels', '/blog/dry-cleaning-vs-washing-care-labels'),
           ('Ironing and pressing', '/services/ironing')]},
]
