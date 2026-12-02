import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'applied_stoic'
THEME = 'marble'
SOURCES = ['https://dn760003.eu.archive.org/0/items/adluciliumepistu01sene/adluciliumepistu01sene.pdf']

CAPTION = """11:40 p.m. and the upstairs neighbor is dragging furniture again. Seneca lived over a Roman bathhouse, so he knew the feeling. Then he asked a better question: "For of what benefit is a quiet neighbourhood, if our emotions are in an uproar?"

Bust photo: Marcus Cyron, CC BY-SA 3.0 (cropped and toned).
Source: Seneca, Moral Letters to Lucilius, Letter 56, tr. Richard M. Gummere.

#stoicism #seneca #noise #neighbors #sleep #stoic"""

SLIDES = [
    ('I', '<div class=kick>Applied Stoicism</div><div class=rule></div>\n<div class=hook>11:40 p.m. Upstairs is <em>moving furniture again.</em></div>\n<div class=sub>Thud. Scrape. Thud.<br><em>And you&rsquo;re lying there keeping score.</em></div>' + portrait('seneca-1', height=500)),
    ('II', "<div class=kick>Who&rsquo;s talking</div><div class=rule></div>\n<h2>Seneca, who lived over a bathhouse.</h2>\n<p>In Letter 56 to his friend Lucilius he describes the racket coming up from below.</p>\n<p class=strong>His complaint could have been yours.</p>"),
    ('III', '<div class=kick>Letter 56</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:72px">I have lodgings right over a bathing establishment. So picture to yourself the assortment of sounds, which are strong enough to make me hate my very powers of hearing!</div>\n<div class=cite>Seneca &middot; Letter 56 &middot; tr. Richard M. Gummere</div>'),
    ('IV', '<div class=kick>Then he turns it around</div>\n<span class=qm>&ldquo;</span>\n<div class=q style="font-size:82px">For of what benefit is a quiet neighbourhood, if our emotions are in an uproar?</div>\n<div class=cite>Seneca &middot; Letter 56 &middot; tr. Richard M. Gummere</div>'),
    ('V', '<div class=kick>Your version</div><div class=rule></div>\n<h2>The thud lasts two seconds. Your replay lasts an hour.</h2>\n<p>You start writing the note for their door. Then you check the clock and get mad all over again.</p>\n<p class=strong>Seneca saw it too: a man who &ldquo;complains that he has heard sounds, when he has not heard them at all.&rdquo;</p>'),
    ('VI', '<div class=kick>Try it tonight</div><div class=rule></div>\n<h2>Separate the noise from the uproar.</h2>\n<ul class=steps>\n<li><span class=n>1</span><span class=t><b>Hear</b> it once, plainly: &ldquo;That&rsquo;s a chair.&rdquo; No story attached.</span></li>\n<li><span class=n>2</span><span class=t><b>Ask</b> whether the noise is keeping you up, or the argument you&rsquo;re having in your head.</span></li>\n<li><span class=n>3</span><span class=t><b>Act</b> on the part you control: earplugs, a fan, or a friendly word tomorrow.</span></li>\n</ul>'),
    ('VII', '<div class=kick>Remember</div><div class=rule></div>\n<div class=big style="font-size:84px">The noise is upstairs.<br><em>The uproar is yours.</em></div>\n<div class=cta>Send this to someone<br>with <em>thin ceilings.</em></div>\n' + STOIC_FOLLOW),
]
