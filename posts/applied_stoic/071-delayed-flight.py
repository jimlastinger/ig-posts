import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'applied_stoic'
THEME = 'journal'
SOURCES = ['https://classics.mit.edu/Epictetus/discourses.1.one.html', 'https://archive.org/details/discoursesofepic00epicrich']

CAPTION = """The board just flipped to DELAYED. Epictetus: "I must go into exile. Does any man then hinder me from going with smiles and cheerfulness and contentment?" The wait happens either way, but how you spend it is up to you.

Source: Epictetus, Discourses 1.1, tr. George Long.

#stoicism #epictetus #holidaytravel #flightdelay #patience #stoic"""

SLIDES = [
    ('I', '<div class=kick>Applied Stoicism</div><div class=rule></div>\n<div class=hook>Gate B12. The board just flipped to <em>DELAYED.</em></div>\n<div class=sub>Two more hours in the terminal.<br><em>The whole gate groans at once.</em></div>' + portrait('epictetus-1')),
    ('II', "<div class=kick>Who&rsquo;s talking</div><div class=rule></div>\n<h2>Epictetus, a teacher who started out as a slave.</h2>\n<p>Nearly two thousand years ago he taught in Greece. His student Arrian wrote the lessons down as the <i>Discourses</i>.</p>\n<p class=strong>The very first chapter is about what&rsquo;s up to you and what isn&rsquo;t.</p>"),
    ('III', '<div class=kick>Book One, Chapter One</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:70px">I must die. Must I then die lamenting? I must be put in chains. Must I then also lament? I must go into exile. Does any man then hinder me from going with smiles and cheerfulness and contentment?</div>\n<div class=cite>Epictetus &middot; Discourses 1.1 &middot; tr. George Long</div>'),
    ('IV', '<div class=kick>Your version</div><div class=rule></div>\n<h2>You have to wait. Do you also have to stew?</h2>\n<p>He&rsquo;s talking about death, chains and exile. You&rsquo;re talking about a 4:10 that now leaves at 6:10.</p>\n<p class=strong>Same move, smaller stakes. The delay is the airline&rsquo;s call. What you do with the two hours is yours.</p>'),
    ('V', '<div class=kick>Two parts</div><div class=rule></div>\n<h2>Every bad break comes in two pieces.</h2>\n<p>The first is the thing itself: the delay, the missed connection, the night in an airport hotel.</p>\n<p class=strong>The second is the complaining you add on top. You can&rsquo;t refuse the first one, but nobody can make you take the second.</p>'),
    ('VI', '<div class=kick>Try it today</div><div class=rule></div>\n<h2>Split it in two.</h2>\n<ul class=steps>\n<li><span class=n>1</span><span class=t><b>Name</b> the part you can&rsquo;t change: &ldquo;The flight leaves at 6:10.&rdquo;</span></li>\n<li><span class=n>2</span><span class=t><b>Ask</b> his question: &ldquo;Must I then also lament?&rdquo;</span></li>\n<li><span class=n>3</span><span class=t><b>Pick</b> one good use of the wait. Call your mom, or finally start that book.</span></li>\n</ul>'),
    ('VII', '<div class=kick>Remember</div><div class=rule></div>\n<div class=big style="font-size:84px">You have to wait.<br><em>You don&rsquo;t have to suffer.</em></div>\n<div class=cta>Send this to someone<br>who&rsquo;s <em>flying home this month.</em></div>\n' + STOIC_FOLLOW),
]
