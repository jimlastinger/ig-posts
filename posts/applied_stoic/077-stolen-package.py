import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'applied_stoic'
THEME = 'journal'
SOURCES = ['https://classics.mit.edu/Epictetus/discourses.mb.txt']

CAPTION = """Your package is gone from the porch. Someone stole Epictetus's iron lamp, too. He didn't go hunting for the thief. He told himself he'd find a clay one tomorrow. Elsewhere he noted that the thief paid the steeper price: "for a lamp he became a thief."

Source: Epictetus, Discourses 1.18 and 1.29, tr. George Long.

#stoicism #epictetus #porchpirates #holidayshopping #mindset #stoic"""

SLIDES = [
    ('I', '<div class=kick>Applied Stoicism</div><div class=rule></div>\n<div class=hook>The doorbell video. <em>Your package, walking away.</em></div>\n<div class=sub>You watch it three times.<br><em>Then you start typing the neighborhood post.</em></div>' + portrait('epictetus-1')),
    ('II', "<div class=kick>Who&rsquo;s talking</div><div class=rule></div>\n<h2>Epictetus, a teacher who started life as a slave.</h2>\n<p>He kept an iron lamp by the shrine to his household gods.</p>\n<p class=strong>Then one day he heard a noise at the door.</p>"),
    ('III', '<div class=kick>Discourses 1.18</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:70px">I also lately had an iron lamp placed by the side of my household gods: hearing a noise at the door, I ran down, and found that the lamp had been carried off.</div>\n<div class=cite>Epictetus &middot; Discourses 1.18 &middot; tr. George Long</div>'),
    ('IV', '<div class=kick>What he did next</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:66px">I reflected that he who had taken the lamp had done nothing strange. What then? To-morrow, I said, you will find an earthen lamp: for a man only loses that which he has.</div>\n<div class=cite>Epictetus &middot; Discourses 1.18 &middot; tr. George Long</div>\n<div class=note>No manhunt. Next time, a clay lamp would do.</div>'),
    ('V', '<div class=kick>Elsewhere, he did the math</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:68px">But the man bought the lamp at this price: for a lamp he became a thief, a faithless fellow, and like a wild beast.</div>\n<div class=cite>Epictetus &middot; Discourses 1.29 &middot; tr. George Long</div>\n<div class=note>You&rsquo;re out a box. The thief paid with his character.</div>'),
    ('VI', '<div class=kick>Try it today</div><div class=rule></div>\n<h2>Deal with it, then drop it.</h2>\n<ul class=steps>\n<li><span class=n>1</span><span class=t><b>Do</b> the useful part: report it, ask for a refund, get a lockbox.</span></li>\n<li><span class=n>2</span><span class=t><b>Name</b> what you lost: a thing, and only a thing.</span></li>\n<li><span class=n>3</span><span class=t><b>Skip</b> the angry post. The thief won&rsquo;t read it.</span></li>\n</ul>'),
    ('VII', '<div class=kick>Remember</div><div class=rule></div>\n<div class=big style="font-size:84px">He lost a lamp.<br><em>He kept his calm.</em></div>\n<div class=cta>Send this to someone<br>who <em>just lost a package.</em></div>\n' + STOIC_FOLLOW),
]
