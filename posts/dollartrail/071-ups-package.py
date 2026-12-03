import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'dollartrail'
THEME = 'ledger'
TRAIL = '071'
FOLLOWING = 'One UPS package'
SOURCES = ['https://www.sec.gov/Archives/edgar/data/0001090727/000162828026008432/ups-20251231.htm']

CAPTION = """In 2025 UPS took in $13.21 for the average package it moved in the U.S., up from $12.34. It kept about 87 cents of that as operating profit. More than half went to pay its people.

Data: United Parcel Service, Inc. Form 10-K for 2025 (SEC filing). U.S. Domestic Package revenue per piece and operating profit; costs split using UPS's company-wide expense mix; our math. $13.21 is what shippers paid UPS on average, not a store counter price.

How many boxes are you shipping this month?

#ups #shipping #packages #holidayshopping #personalfinance #dollartrail"""

SLIDES = [
    '<div class=tag>Trail No. 071</div>\n<div class=hook style="font-size:100px">One UPS package: $13.21. <em>UPS keeps about 87 cents.</em></div>\n<div class=hook2>Over half pays the people who move it.</div>\n<div class=mini style="margin-top:60px">Source: United Parcel Service, Inc. Form 10-K, 2025 (SEC filing). $13.21 = average U.S. Domestic revenue per piece. Costs split by UPS&rsquo;s company-wide expense mix (our math).</div>',
    stack([(56.2, R, "56.2%"), (12.3, Y, "12.3%"), (5.0, BL, "5.0%"), (7.9, P, "7.9%"), (12.0, G, "12.0%"), (6.6, T, "6.6%")],
          [("Pay + benefits", "$7.42", R), ("Hired transport", "$1.62", Y), ("Fuel", "$0.66", BL), ("Upkeep", "$1.05", P), ("Everything else", "$1.59", G), ("Operating profit", "$0.87", T)],
          "Costs split by UPS&rsquo;s 2025 company-wide cost mix. Upkeep = repairs + depreciation. Our math.",
          "Where $13.21<br>goes.", height=600),
    stop(1, 4, "You drop off the box", "$13.21", "AVERAGE U.S. REVENUE PER PIECE &middot; 2025",
         ["Ground averaged <b>$11.60</b>, Next Day Air <b>$25.55</b>. The overall average rose 7.1% from $12.34."],
         "UPS cites better customer and product mix, and the full-year effect of an average 5.9% rate increase.", G),
    stop(2, 4, "The people", "$7.42", "PAY AND BENEFITS (COMPANY-WIDE MIX)",
         ["Compensation and benefits were <b>$48.6 billion</b>, 60.2% of UPS&rsquo;s operating costs."],
         "UPS cut about 48,000 operational positions in 2025, including 15,000 fewer seasonal ones.", R),
    stop(3, 4, "Moving the box", "$4.92", "TRANSPORT, FUEL, VEHICLES, EVERYTHING ELSE",
         ["Hired transport <b>$1.62</b>, fuel $0.66, upkeep (repairs and depreciation) of vehicles and buildings $1.05, other costs $1.59."],
         "UPS closed daily operations at 93 buildings in 2025; 85 closed for good.", Y),
    stop(4, 4, "What UPS keeps", "$0.87", "U.S. DOMESTIC OPERATING PROFIT",
         ["The U.S. package business earned <b>$3.9 billion</b> on $59.5 billion of revenue, a 6.6% margin (7.2% in 2024)."],
         "13.21 &times; 6.6% = 0.87 (our math). This is before interest and taxes.", T),
    '<div class=tag>Detour</div>\n<h2>U.S. packages UPS moved in a year, in billions</h2>\n' + cmp([(4.85, "4.85B", False), (4.41, "4.41B", True)],
        ["2024", "2025"]) + '\n<div class=mini style="margin-top:24px">Average daily volume (19.2 million, then 17.5 million) times operating days (253, then 252); our math. UPS: volume fell, &ldquo;driven by planned volume declines from our largest customer.&rdquo; Fewer boxes, more money per box.</div>',
    '<div class=tag>End of the trail</div>\n<div class=hook style="font-size:88px">One UPS package: $13.21.<br><em>UPS keeps about 87 cents.</em></div>\n<div class=cta>Send this to the friend<br>with <em>a porch full of boxes.</em></div>\n<div class=src>' + DT_FOLLOW + '<br><br>Source: United Parcel Service, Inc. Annual Report on Form 10-K for the fiscal year ended Dec. 31, 2025 (SEC filing): U.S. Domestic Package results and consolidated operating expenses. Per-package split: our math.</div>',
]
