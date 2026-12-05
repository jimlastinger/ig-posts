import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'applied_stoic'
THEME = 'marble'
SOURCES = ['https://gutenberg.org/files/10661/10661-h/10661-h.htm']

CAPTION = """The lot is full, someone just cut the line, and you still haven't found the gift. Epictetus would tell you to see all of that coming before you leave the house, and to go with two goals: get the thing, and keep your head. "...I shall not maintain it so if I am vexed at what happens."

Source: Epictetus, Enchiridion 4, tr. George Long.

#stoicism #epictetus #holidayshopping #patience #mindset #stoic"""

SLIDES = [
    ('I', '<div class=kick>Applied Stoicism</div><div class=rule></div>\n<div class=hook>Holiday shopping. <em>The parking lot is already a fight.</em></div>\n<div class=sub>Someone cuts in. Someone leans on the horn.<br><em>You haven&rsquo;t even gone inside yet.</em></div>' + portrait('epictetus-1')),
    ('II', "<div class=kick>Who&rsquo;s talking</div><div class=rule></div>\n<h2>Epictetus, the teacher who was born a slave.</h2>\n<p>A student wrote down his lessons. A short handbook of them is called the <i>Enchiridion</i>.</p>\n<p class=strong>Section 4 is about a crowded Roman bath.</p>"),
    ('III', '<div class=kick>Enchiridion 4</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:68px">When you are going to take in hand any act remind yourself what kind of an act it is. If you are going to bathe, place before yourself what happens in the bath; some splashing the water, others pushing against one another, others abusing one another, and some stealing&hellip;</div>\n<div class=cite>Epictetus &middot; Enchiridion 4 &middot; tr. George Long</div>'),
    ('IV', '<div class=kick>Your version</div><div class=rule></div>\n<h2>Swap the bath for the mall.</h2>\n<p>A full lot. A long line. A cart in the middle of the aisle. Someone rude at the register.</p>\n<p class=strong>In December, none of that is a surprise. So stop acting surprised by it.</p>'),
    ('V', '<div class=kick>Same section</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:62px">I now intend to bathe, and to maintain my will in a manner conformable to nature&hellip; It was not this only that I intended, but I intended also to maintain my will in a way conformable to nature; but I shall not maintain it so if I am vexed at what happens.</div>\n<div class=cite>Epictetus &middot; Enchiridion 4 &middot; tr. George Long</div>\n<div class=note>You went out with two jobs: buy the gift, and stay yourself while you do it.</div>'),
    ('VI', '<div class=kick>Try it before you leave</div><div class=rule></div>\n<h2>Picture the mall.</h2>\n<ul class=steps>\n<li><span class=n>1</span><span class=t><b>Picture</b> the trip: the lot, the line, one rude stranger.</span></li>\n<li><span class=n>2</span><span class=t><b>Say</b> both goals out loud: get the gift, and keep my head.</span></li>\n<li><span class=n>3</span><span class=t><b>When</b> it happens, remember you already saw it coming.</span></li>\n</ul>'),
    ('VII', '<div class=kick>Remember</div><div class=rule></div>\n<div class=big style="font-size:84px">Expect the crowd.<br><em>Keep your head anyway.</em></div>\n<div class=cta>Send this to whoever<br><em>drives on the next shopping run.</em></div>\n' + STOIC_FOLLOW),
]
