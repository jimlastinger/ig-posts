import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'applied_stoic'
THEME = 'marble'
SOURCES = ['https://classics.mit.edu/Antoninus/meditations.4.four.html', 'https://classics.mit.edu/Antoninus/meditations.12.twelve.html']

CAPTION = """First cold morning of the year, and the car just clicks. Marcus Aurelius wrote that whatever happens is "as familiar and well known as the rose in spring and the fruit in summer." Batteries die in the cold. Skip the shock and call for a jump.

Source: Marcus Aurelius, Meditations 4.44 and 12.13, tr. George Long.

#stoicism #marcusaurelius #wintermornings #carproblems #mindset #stoic"""

SLIDES = [
    ('I', '<div class=kick>Applied Stoicism</div><div class=rule></div>\n<div class=hook>7:40 a.m. You turn the key. <em>Click.</em></div>\n<div class=sub>First freezing morning of the year.<br><em>And you&rsquo;re already late.</em></div>' + portrait('marcus-2', drop=0.28)),
    ('II', "<div class=kick>Who&rsquo;s talking</div><div class=rule></div>\n<h2>Marcus Aurelius, the Roman emperor.</h2>\n<p>He wrote notes to himself, some of them in army camps on the frontier.</p>\n<p class=strong>In Book 4 he wrote about roses and fruit.</p>"),
    ('III', '<div class=kick>Meditations 4.44</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:72px">Everything which happens is as familiar and well known as the rose in spring and the fruit in summer; for such is disease, and death, and calumny, and treachery, and whatever else delights fools or vexes them.</div>\n<div class=cite>Marcus Aurelius &middot; Meditations 4.44 &middot; tr. George Long</div>'),
    ('IV', '<div class=kick>Your version</div><div class=rule></div>\n<h2>Cold weather kills batteries.</h2>\n<p>Everyone knows it. It happens on some street every winter morning. It just never feels like it should happen to you.</p>\n<p class=strong>The click is just a click. The &ldquo;why me?&rdquo; is what wrecks the morning.</p>'),
    ('V', '<div class=kick>Book 12, the last book</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:84px">How ridiculous and what a stranger he is who is surprised at anything which happens in life.</div>\n<div class=cite>Marcus Aurelius &middot; Meditations 12.13 &middot; tr. George Long</div>\n<div class=note>Eight books later, he needed the same reminder.</div>'),
    ('VI', '<div class=kick>Try it this winter</div><div class=rule></div>\n<h2>Expect the click.</h2>\n<ul class=steps>\n<li><span class=n>1</span><span class=t><b>Name</b> the cold-weather problem you can see coming, like a weak battery.</span></li>\n<li><span class=n>2</span><span class=t><b>Prepare</b> for it tonight. Cables in the trunk, or an earlier alarm.</span></li>\n<li><span class=n>3</span><span class=t><b>When</b> it happens, skip the &ldquo;why me?&rdquo; and go straight to the fix.</span></li>\n</ul>'),
    ('VII', '<div class=kick>Remember</div><div class=rule></div>\n<div class=big style="font-size:84px">Roses in spring.<br><em>Dead batteries in December.</em></div>\n<div class=cta>Send this to the one<br>who <em>always has the jumper cables.</em></div>\n' + STOIC_FOLLOW),
]
