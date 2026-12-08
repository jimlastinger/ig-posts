import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'dollartrail'
THEME = 'receipt'
TRAIL = '076'
FOLLOWING = 'A $20 Dollar General run'
SOURCES = ['https://www.sec.gov/Archives/edgar/data/29534/000110465926026697/tm268519d1_ex99.htm']

CAPTION = """Spend $20 at Dollar General and the store keeps about 71 cents. $13.87 pays for what's in your bag. And most of what it sells falls under one label, consumables: 82% of sales.

Data: Dollar General Corporation fourth-quarter and fiscal 2025 results, year ended Jan. 30, 2026 (SEC filing, March 2026). Each figure is its share of $42.7 billion in net sales, applied to $20 before sales tax; our math.

What's always in your Dollar General bag?

#dollargeneral #groceries #shopping #budget #personalfinance #dollartrail"""

SLIDES = [
    '<div class=tag>Trail No. 076</div>\n<div class=hook style="font-size:100px">A $20 Dollar General run. <em>The store keeps 71&cent;.</em></div>\n<div class=hook2>Almost $14 of it pays for the stuff in the bag.</div>\n<div class=mini style="margin-top:60px">Source: Dollar General Corporation Q4 and fiscal 2025 results (year ended Jan. 30, 2026; SEC filing). Each figure = its share of $42.7 billion in net sales, applied to $20 before sales tax (our math).</div>',
    stack([(69.34, R, "69.3%"), (25.50, Y, "25.5%"), (1.62, P, ""), (3.54, T, "")],
          [("The goods", "$13.87", R), ("Running the stores", "$5.10", Y), ("Interest + taxes", "$0.32", P), ("Net income", "$0.71", T), ("Total", "$20.00", "transparent")],
          "Dollar General fiscal 2025 cost of goods sold, selling, general and administrative expenses, interest, other expense, income taxes and net income, as shares of net sales. Rounded (our math).",
          "Where $20<br>goes.", height=700),
    stop(1, 5, "You check out", "$20.00", "NET SALES &middot; FISCAL 2025",
         ["Dollar General took in <b>$42.7 billion</b>, up 5.2% from $40.6 billion. Same-store sales rose <b>3.0%</b>."],
         "It ended the year with 20,893 stores, up from 20,594.", G),
    stop(2, 5, "What&rsquo;s in the bag", "$13.87", "COST OF GOODS SOLD",
         ["The goods cost Dollar General <b>$29.6 billion</b>, 69.3% of sales. Its gross profit rate rose to <b>30.66%</b> from 29.59%."],
         "Mainly lower shrink, higher markups and less damaged inventory, the company said.", R),
    stop(3, 5, "Running 20,893 stores", "$5.10", "SELLING, GENERAL AND ADMINISTRATIVE",
         ["Selling, general and administrative costs came to <b>$10.9 billion</b>, 25.5% of sales."],
         "That left $1.03 of operating profit per $20 (our math).", Y),
    stop(4, 5, "Interest and taxes", "$0.32", "INTEREST, OTHER EXPENSE, INCOME TAXES",
         ["Net interest came to <b>$230.6 million</b>. Income taxes took <b>$452.3 million</b>."],
         "0.11 interest + 0.00 other + 0.21 taxes = 0.32 (our math).", P),
    stop(5, 5, "What Dollar General keeps", "$0.71", "NET INCOME &middot; FISCAL 2025",
         ["Net income was <b>$1.51 billion</b>, up from $1.13 billion the year before."],
         "1.03 &minus; 0.32 = 0.71 (our math).", T),
    '<div class=tag>Detour</div>\n<h2>What people buy there</h2>\n' + cmp([(35053.2, "82%", True), (4327.4, "10%", False), (2213.5, "5%", False), (1130.3, "3%", False)],
        ["Consumables", "Seasonal", "Home", "Apparel"]) + '\n<div class=mini style="margin-top:24px">Share of fiscal 2025 net sales by category. Consumables: $35.1 billion, up 5.0%. Rounded (our math).</div>',
    '<div class=tag>End of the trail</div>\n<div class=hook style="font-size:88px">A $20 Dollar General run.<br><em>The store keeps 71&cent;.</em></div>\n<div class=cta>Send this to the friend<br>who <em>&ldquo;just runs in for one thing.&rdquo;</em></div>\n<div class=src>' + DT_FOLLOW + '<br><br>Source: Dollar General Corporation Reports Strong Fourth Quarter and Fiscal Year 2025 Results (SEC filing, March 2026): consolidated statements of income, net sales by category, store count. Per-$20 figures: our math.</div>',
]
