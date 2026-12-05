import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'dollartrail'
THEME = 'receipt'
TRAIL = '073'
FOLLOWING = 'A year of Chewy orders'
SOURCES = ['https://www.sec.gov/Archives/edgar/data/1766502/000176650226000034/chwy-20260201.htm']

CAPTION = """The average Chewy customer spent $591 there last year. About $415 of that paid for the food, litter and toys themselves. Chewy kept $10.44.

Data: Chewy, Inc. Form 10-K for fiscal 2025, the year ended Feb. 1, 2026 (SEC filing). $591 is net sales per active customer; split using company-wide shares of net sales; our math.

Is your pet on Autoship?

#chewy #pets #dogsofinstagram #catsofinstagram #personalfinance #dollartrail"""

SLIDES = [
    '<div class=tag>Trail No. 073</div>\n<div class=hook style="font-size:100px">A year of Chewy orders: $591. <em>Chewy keeps $10.44.</em></div>\n<div class=hook2>Seven out of every ten dollars pay for what&rsquo;s in the box.</div>\n<div class=mini style="margin-top:60px">Source: Chewy, Inc. Form 10-K, fiscal 2025 (year ended Feb. 1, 2026; SEC filing). $591 = net sales per active customer. Split by company-wide shares of $12.6 billion in net sales (our math).</div>',
    stack([(70.2, R, "70.2%"), (21.2, Y, "21.2%"), (6.5, BL, "6.5%"), (0.3, P, ""), (1.8, T, "")],
          [("Cost of the products", "$414.95", R), ("Selling, general, admin", "$125.44", Y), ("Advertising + marketing", "$38.69", BL), ("Income taxes", "$1.90", P), ("Net income", "$10.44", T)],
          "Shares of fiscal 2025 net sales, applied to $591. Interest and other income adds 42&cent;. Our math.",
          "Where $591<br>goes.", height=600),
    stop(1, 5, "Your year of orders", "$591", "NET SALES PER ACTIVE CUSTOMER",
         ["Up from <b>$578</b> the year before. Chewy counted <b>21.3 million</b> active customers, people who ordered at least once in the past 364 days."],
         "$12.6 billion in sales &divide; 21.3 million customers.", G),
    stop(2, 5, "What&rsquo;s in the box", "$414.95", "COST OF GOODS SOLD",
         ["Kibble, litter, toys and everything else Chewy shipped cost it <b>$8.85 billion</b>, 70.2% of sales."],
         "What&rsquo;s left, the gross margin, was 29.8% (29.2% the year before).", R),
    stop(3, 5, "Running Chewy", "$125.44", "SELLING, GENERAL AND ADMINISTRATIVE",
         ["SG&amp;A came to <b>$2.67 billion</b>, 21.2% of sales."],
         "Chewy had about 18,000 full- and part-time employees on Feb. 1, 2026.", Y),
    stop(4, 5, "Getting your attention", "$38.69", "ADVERTISING AND MARKETING",
         ["Chewy spent <b>$824.9 million</b> on advertising and marketing, 6.5% of sales, down from 6.8%."],
         "That left $11.92 of operating income per $591 (our math).", BL),
    stop(5, 5, "What Chewy keeps", "$10.44", "NET INCOME &middot; FISCAL 2025",
         ["Net income was <b>$222.8 million</b>, 1.8% of sales. Income taxes took <b>$40.5 million</b> ($1.90)."],
         "11.92 + 0.42 interest and other &minus; 1.90 taxes = 10.44 (our math).", T),
    '<div class=tag>Detour</div>\n<h2>Autoship&rsquo;s share of Chewy&rsquo;s sales</h2>\n' + cmp([(79.2, "79.2%", False), (83.3, "83.3%", True)],
        ["Fiscal 2024", "Fiscal 2025"]) + '\n<div class=mini style="margin-top:24px">Sales to Autoship customers reached $10.5 billion, up from $9.4 billion.</div>',
    '<div class=tag>End of the trail</div>\n<div class=hook style="font-size:88px">A year of Chewy orders: $591.<br><em>Chewy keeps $10.44.</em></div>\n<div class=cta>Send this to the friend<br>whose <em>dog gets more packages than they do.</em></div>\n<div class=src>' + DT_FOLLOW + '<br><br>Source: Chewy, Inc. Annual Report on Form 10-K for fiscal 2025, the year ended Feb. 1, 2026 (SEC filing): results of operations, active customers, net sales per active customer and Autoship customer sales. Per-customer split: our math.</div>',
]
