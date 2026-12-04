import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'applied_stoic'
THEME = 'journal'
SOURCES = ['https://classics.mit.edu/Antoninus/meditations.mb.txt']

CAPTION = """Every holiday he makes the same comment, and every year it still gets to you. Marcus Aurelius thought being surprised by it was the odd part: "it is a shame to be surprised if the fig-tree produces figs..." Expect the comment. Then decide, ahead of time, how you'll answer it.

Source: Marcus Aurelius, Meditations 8.15 and 8.14, tr. George Long.
Bust photo: Pierre-Selim, CC BY-SA 3.0 (cropped and toned).

#stoicism #marcusaurelius #holidays #family #difficultpeople #stoic"""

SLIDES = [
    ('I', '<div class=kick>Applied Stoicism</div><div class=rule></div>\n<div class=hook>Holiday dinner. He makes <em>the same comment again.</em></div>\n<div class=sub>Same uncle. Same line.<br><em>And it still gets to you.</em></div>' + portrait('marcus-1')),
    ('II', "<div class=kick>Who&rsquo;s talking</div><div class=rule></div>\n<h2>Marcus Aurelius, the Roman emperor.</h2>\n<p>He kept a private notebook of reminders to himself. We know it as the <i>Meditations</i>.</p>\n<p class=strong>In Book 8 he wrote about a fig tree.</p>"),
    ('III', '<div class=kick>Meditations 8.15</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:78px">Remember that as it is a shame to be surprised if the fig-tree produces figs, so it is to be surprised if the world produces such and such things of which it is productive&hellip;</div>\n<div class=cite>Marcus Aurelius &middot; Meditations 8.15 &middot; tr. George Long</div>'),
    ('IV', '<div class=kick>Your version</div><div class=rule></div>\n<h2>You knew it was coming.</h2>\n<p>He&rsquo;s brought it up at every dinner for ten years. A fig tree grows figs. This uncle makes this comment.</p>\n<p class=strong>What really stings is getting caught off guard by it, every single year.</p>'),
    ('V', '<div class=kick>One entry earlier, 8.14</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:64px">Whatever man thou meetest with, immediately say to thyself: What opinions has this man about good and bad?&hellip; it will seem nothing wonderful or strange to me, if he does such and such things&hellip;</div>\n<div class=cite>Marcus Aurelius &middot; Meditations 8.14 &middot; tr. George Long</div>\n<div class=note>Once you know what someone believes, the comment makes sense. You don&rsquo;t have to agree with it.</div>'),
    ('VI', '<div class=kick>Try it before dinner</div><div class=rule></div>\n<h2>Expect the fig.</h2>\n<ul class=steps>\n<li><span class=n>1</span><span class=t><b>Name</b> the comment you know is coming, word for word.</span></li>\n<li><span class=n>2</span><span class=t><b>Ask</b> what he believes that makes him say it.</span></li>\n<li><span class=n>3</span><span class=t><b>Pick</b> your answer now: one calm sentence, or a change of subject.</span></li>\n</ul>'),
    ('VII', '<div class=kick>Remember</div><div class=rule></div>\n<div class=big style="font-size:84px">Fig trees grow figs.<br><em>Don&rsquo;t act surprised.</em></div>\n<div class=cta>Send this to the one<br>who <em>sits next to him at dinner.</em></div>\n' + STOIC_FOLLOW),
]
