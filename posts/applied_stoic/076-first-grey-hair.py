import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'applied_stoic'
THEME = 'fresco'
SOURCES = ['https://dn760003.eu.archive.org/0/items/adluciliumepistu01sene/adluciliumepistu01sene.pdf']

CAPTION = """You lean into the bathroom mirror and there it is: a grey hair. Seneca had a worse day. He chewed out his caretaker over some sad old trees. He had planted those trees himself. A few lines later in the same letter, he wrote: "Let us cherish and love old age; for it is full of pleasure if one knows how to use it."

Bust photo: Marcus Cyron, CC BY-SA 3.0 (cropped and toned).
Source: Seneca, Moral Letters to Lucilius, Letter 12, tr. Richard M. Gummere.

#stoicism #seneca #aging #birthday #mindset #stoic"""

SLIDES = [
    ('I', '<div class=kick>Applied Stoicism</div><div class=rule></div>\n<div class=hook>The bathroom mirror. <em>A grey hair.</em></div>\n<div class=sub>You pull it out. You find another one.<br><em>Then you do the math on your age.</em></div>' + portrait('seneca-1', height=500)),
    ('II', "<div class=kick>Who&rsquo;s talking</div><div class=rule></div>\n<h2>Seneca, on a visit to his old country house.</h2>\n<p>He told the story to his friend Lucilius in Letter 12.</p>\n<p class=strong>It didn&rsquo;t go well for him.</p>"),
    ('III', '<div class=kick>Letter 12</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:72px">Wherever I turn, I see evidences of my advancing years.</div>\n<div class=cite>Seneca &middot; Letter 12 &middot; tr. Richard M. Gummere</div>'),
    ('IV', '<div class=kick>What happened</div><div class=rule></div>\n<h2>He yelled about the trees.</h2>\n<p>No leaves, gnarled branches. Somebody wasn&rsquo;t watering them. His caretaker swore he was trying, but the trees were just old.</p>\n<p class=strong>&ldquo;Between you and me, I had planted those trees myself.&rdquo;</p>'),
    ('V', '<div class=kick>Then he turns it around</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:76px">Let us cherish and love old age; for it is full of pleasure if one knows how to use it.</div>\n<div class=cite>Seneca &middot; Letter 12 &middot; tr. Richard M. Gummere</div>\n<div class=note>Keep the grey hair. Drop the insult you hear in it.</div>'),
    ('VI', '<div class=kick>Try it this week</div><div class=rule></div>\n<h2>Spend the year you&rsquo;re in.</h2>\n<ul class=steps>\n<li><span class=n>1</span><span class=t><b>Notice</b> the sting when something reminds you of your age.</span></li>\n<li><span class=n>2</span><span class=t><b>Name</b> one thing you can do now that you couldn&rsquo;t do ten years ago.</span></li>\n<li><span class=n>3</span><span class=t><b>Use</b> it today, on purpose.</span></li>\n</ul>'),
    ('VII', '<div class=kick>Remember</div><div class=rule></div>\n<div class=big style="font-size:84px">You planted those years.<br><em>Enjoy them.</em></div>\n<div class=cta>Send this to someone<br>with <em>a birthday coming up.</em></div>\n' + STOIC_FOLLOW),
]
