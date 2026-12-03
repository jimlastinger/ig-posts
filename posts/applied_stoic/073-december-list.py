import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'applied_stoic'
THEME = 'fresco'
SOURCES = ['https://classics.mit.edu/Antoninus/meditations.9.nine.html']

CAPTION = """December, and the list keeps growing: gifts, the office party, flights, a deadline before the break. Marcus Aurelius ran an empire and still wrote that his trouble "was not outside, but within and in my opinions." The list is just a list. Do the next thing on it.

Source: Marcus Aurelius, Meditations 9.13 and 9.12, tr. George Long.

#stoicism #marcusaurelius #holidaystress #overwhelm #todolist #stoic"""

SLIDES = [
    ('I', '<div class=kick>Applied Stoicism</div><div class=rule></div>\n<div class=hook>December. The list <em>won&rsquo;t stop growing.</em></div>\n<div class=sub>Gifts. Flights. The party. The deadline.<br><em>And it&rsquo;s only the 3rd.</em></div>' + portrait('marcus-2', drop=0.28)),
    ('II', "<div class=kick>Who&rsquo;s talking</div><div class=rule></div>\n<h2>Marcus Aurelius, who had a longer list.</h2>\n<p>He ran the Roman Empire through war and plague, and kept a private notebook of reminders to himself.</p>\n<p class=strong>In Book 9 he wrote down one good day.</p>"),
    ('III', '<div class=kick>Meditations 9.13</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:84px">To-day I have got out of all trouble, or rather I have cast out all trouble, for it was not outside, but within and in my opinions.</div>\n<div class=cite>Marcus Aurelius &middot; Meditations 9.13 &middot; tr. George Long</div>'),
    ('IV', '<div class=kick>Your version</div><div class=rule></div>\n<h2>The list isn&rsquo;t what&rsquo;s crushing you.</h2>\n<p>It&rsquo;s twelve lines of tasks. What weighs a ton is the story on top of it: &ldquo;I&rsquo;ll never get it all done, and it has to be perfect.&rdquo;</p>\n<p class=strong>The tasks are outside. The panic is the part Marcus says you can drop.</p>'),
    ('V', '<div class=kick>Just before, in 9.12</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:72px">Labour not as one who is wretched, nor yet as one who would be pitied or admired&hellip;</div>\n<div class=cite>Marcus Aurelius &middot; Meditations 9.12 &middot; tr. George Long</div>\n<div class=note>In other words: skip the &ldquo;I&rsquo;m so slammed&rdquo; speech. Just do the work.</div>'),
    ('VI', '<div class=kick>Try it today</div><div class=rule></div>\n<h2>Shrink the list to one line.</h2>\n<ul class=steps>\n<li><span class=n>1</span><span class=t><b>Write</b> everything down once, so it stops circling in your head.</span></li>\n<li><span class=n>2</span><span class=t><b>Cross out</b> the fear words stuck to each task: &ldquo;perfect,&rdquo; &ldquo;everyone,&rdquo; &ldquo;never.&rdquo;</span></li>\n<li><span class=n>3</span><span class=t><b>Pick</b> the next task and do only that one. Then pick again.</span></li>\n</ul>'),
    ('VII', '<div class=kick>Remember</div><div class=rule></div>\n<div class=big style="font-size:84px">The list is outside.<br><em>The trouble is inside.</em></div>\n<div class=cta>Send this to the one<br>who <em>plans everyone&rsquo;s holidays.</em></div>\n' + STOIC_FOLLOW),
]
