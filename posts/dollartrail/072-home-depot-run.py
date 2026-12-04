import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'dollartrail'
TRAIL = '072'
FOLLOWING = 'One Home Depot run'
SOURCES = ['https://sec.gov/Archives/edgar/data/354950/000162828026019436/hd-20260201.htm']

CAPTION = """The average Home Depot checkout came to $90.56 last year. Home Depot kept about $7.78 of it as profit. Two-thirds, $60.39, paid for the products themselves.

Data: The Home Depot, Inc. Form 10-K for fiscal 2025, the year ended Feb. 1, 2026 (SEC filing). $90.56 is the average ticket (excludes SRS and HD Supply); split using company-wide shares of net sales; our math.

What did your last Home Depot run cost?

#homedepot #diy #homeimprovement #retail #personalfinance #dollartrail"""

SLIDES = [
    '<div class=tag>Trail No. 072</div>\n<div class=hook style="font-size:100px">One Home Depot run: $90.56. <em>Home Depot keeps $7.78.</em></div>\n<div class=hook2>Two-thirds of it pays for what&rsquo;s in your cart.</div>\n<div class=mini style="margin-top:60px">Source: The Home Depot, Inc. Form 10-K, fiscal 2025 (year ended Feb. 1, 2026; SEC filing). $90.56 = average ticket. Split by company-wide shares of $164.7 billion in net sales (our math).</div>',
    stack([(66.7, R, "66.7%"), (18.6, Y, "18.6%"), (2.0, BL, ""), (1.4, P, ""), (2.7, G, ""), (8.6, T, "8.6%")],
          [("Cost of the products", "$60.39", R), ("Stores, staff, admin", "$16.88", Y), ("Depreciation + amortization", "$1.80", BL), ("Interest and other", "$1.26", P), ("Income taxes", "$2.45", G), ("Net earnings", "$7.78", T)],
          "Each line&rsquo;s share of Home Depot&rsquo;s fiscal 2025 net sales, applied to the $90.56 average ticket. Rounded (our math).",
          "Where $90.56<br>goes.", height=640),
    stop(1, 5, "At the register", "$90.56", "AVERAGE TICKET &middot; FISCAL 2025",
         ["Up from <b>$89.31</b>. Home Depot counted <b>1.6 billion</b> customer transactions across <b>2,359 stores</b>."],
         "That&rsquo;s roughly 13,000 checkouts per store every week (our math).", G),
    stop(2, 5, "The stuff in your cart", "$60.39", "COST OF SALES",
         ["Lumber, paint, tools and everything else on the shelves cost Home Depot <b>$109.8 billion</b>, 66.7% of sales."],
         "What&rsquo;s left, the gross margin, was 33.3% (33.4% the year before).", R),
    stop(3, 5, "Running the stores", "$18.68", "SG&amp;A + DEPRECIATION",
         ["Selling, general and administrative costs were <b>$30.7 billion</b> ($16.88). Depreciation and amortization: <b>$3.3 billion</b> ($1.80)."],
         "Home Depot had about 472,400 associates at year end.", Y),
    stop(4, 5, "Interest and taxes", "$3.71", "INTEREST AND OTHER, NET + TAXES",
         ["Interest and other costs (net) took <b>$2.3 billion</b> ($1.26). The income tax provision took <b>$4.4 billion</b> ($2.45)."],
         "1.26 + 2.45 = 3.71 (our math).", P),
    stop(5, 5, "What Home Depot keeps", "$7.78", "NET EARNINGS &middot; FISCAL 2025",
         ["Net earnings were <b>$14.2 billion</b>, 8.6% of sales, down from 9.3% the year before."],
         "90.56 &minus; 60.39 &minus; 18.68 &minus; 3.71 = 7.78 (our math).", T),
    '<div class=tag>Detour</div>\n<h2>The average Home Depot ticket</h2>\n' + cmp([(89.31, "$89.31", False), (90.56, "$90.56", True)],
        ["Fiscal 2024", "Fiscal 2025"]) + '\n<div class=mini style="margin-top:24px">Comparable sales rose 0.3%, &ldquo;primarily reflecting a 1.4% increase in comparable average ticket, partially offset by a 1.0% decrease in comparable customer transactions&hellip;&rdquo; Fewer trips, bigger bills.</div>',
    '<div class=tag>End of the trail</div>\n<div class=hook style="font-size:88px">One Home Depot run: $90.56.<br><em>Home Depot keeps $7.78.</em></div>\n<div class=cta>Send this to the friend<br>who <em>&ldquo;just needs one thing&rdquo; at Home Depot.</em></div>\n<div class=src>' + DT_FOLLOW + '<br><br>Source: The Home Depot, Inc. Annual Report on Form 10-K for fiscal 2025, the 52 weeks ended Feb. 1, 2026 (SEC filing): results of operations, average ticket and customer transactions (excluding HD Supply and SRS). Per-ticket split: our math.</div>',
]
