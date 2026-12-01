import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'dollartrail'
TRAIL = '069'
FOLLOWING = 'A $100 Target run'
SOURCES = ['https://www.sec.gov/Archives/edgar/data/27419/000002741926000016/tgt-20260131.htm']

CAPTION = """Spend $100 at Target and Target keeps $3.54. The biggest piece, $72.07, is cost of sales, and running the stores takes another $23.05.

Data: Target Corp. Form 10-K for fiscal 2025, the year ended Jan. 31, 2026 (SEC filing). Shares of $104.8 billion in net sales applied to $100; our math.

Did you guess Target's cut was bigger or smaller than that?

#target #shopping #retail #holidayshopping #personalfinance #dollartrail"""

SLIDES = [
    '<div class=tag>Trail No. 069</div>\n<div class=hook style="font-size:100px">Spend $100 at Target. <em>Target keeps $3.54.</em></div>\n<div class=hook2>The other $96.46 is already spoken for.</div>\n<div class=mini style="margin-top:60px">Source: Target Corp. Form 10-K, fiscal 2025 (year ended Jan. 31, 2026; SEC filing). Each slice = its share of $104.8 billion in net sales, applied to $100 (our math).</div>',
    stack([(72.07, R, "72.07%"), (20.55, Y, "20.55%"), (2.50, BL, ""), (4.88, T, "")],
          [("Cost of sales", "$72.07", R), ("Selling, general &amp; admin.", "$20.55", Y), ("Depreciation, amortization", "$2.50", BL), ("Operating income", "$4.88", T), ("Total", "$100.00", "transparent")],
          "Target fiscal 2025 cost of sales, SG&amp;A, depreciation and amortization, and operating income, each as a share of net sales. Rounded (our math).",
          "Where $100<br>goes.", height=700),
    stop(1, 4, "At the register", "$100.00", "NET SALES &middot; FISCAL 2025",
         ["Target took in <b>$104.8 billion</b> in net sales and ended the year with <b>1,995 stores</b>."],
         "Food and beverage was the biggest category: $24.1 billion.", G),
    stop(2, 4, "Cost of sales", "$72.07", "COST OF SALES",
         ["The biggest cost on the income statement: <b>$75.5 billion</b>."],
         "What&rsquo;s left after it is the gross margin: 27.9% of sales, down from 28.2% the year before.", R),
    stop(3, 4, "Running the stores", "$23.05", "SG&amp;A + DEPRECIATION",
         ["Selling, general and administrative costs took <b>$21.5 billion</b> ($20.55). Depreciation and amortization took <b>$2.6 billion</b> ($2.50)."],
         "That leaves $4.88 of operating income per $100.", Y),
    stop(4, 4, "What Target keeps", "$3.54", "NET EARNINGS &middot; FISCAL 2025",
         ["Interest cost <b>$0.42</b>, other income added <b>$0.09</b> and taxes took <b>$1.01</b>. Net earnings: <b>$3.7 billion</b>."],
         "4.88 &minus; 0.42 + 0.09 &minus; 1.01 = 3.54 (our math).", T),
    '<div class=tag>Detour</div>\n<h2>What Target kept per $100 of sales</h2>\n' + cmp([(3.84, "$3.84", False), (3.54, "$3.54", True)],
        ["Fiscal 2024", "Fiscal 2025"]) + '\n<div class=mini style="margin-top:24px">Comparable (like-for-like) sales fell 2.6% in fiscal 2025, &ldquo;driven by a 2.2 percent decrease in traffic and a 0.4 percent decrease in average transaction amount.&rdquo;</div>',
    '<div class=tag>End of the trail</div>\n<div class=hook style="font-size:88px">$100 at the register.<br><em>Target keeps $3.54.</em></div>\n<div class=cta>Send this to the friend<br>who <em>never leaves Target under $100.</em></div>\n<div class=src>' + DT_FOLLOW + '<br><br>Source: Target Corp. Annual Report on Form 10-K for fiscal 2025, the 52 weeks ended Jan. 31, 2026 (SEC filing): consolidated statements of operations, net sales by category, rate analysis and comparable sales. Per-$100 figures: our math.</div>',
]
