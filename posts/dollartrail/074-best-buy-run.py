import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'dollartrail'
THEME = 'ledger'
TRAIL = '074'
FOLLOWING = 'A $500 Best Buy run'
SOURCES = ['https://www.sec.gov/Archives/edgar/data/764478/000076447826000009/bby-20260131.htm']

CAPTION = """Drop $500 at Best Buy on gifts this month and about $388 of it pays for the laptops, TVs and headphones themselves. Best Buy keeps $12.82.

Data: Best Buy Co., Inc. Form 10-K for fiscal 2026, the year ended Jan. 31, 2026 (SEC filing). Split using company-wide shares of $41.7 billion in revenue; our math.

What's the biggest thing on your list this year?

#bestbuy #holidayshopping #christmasgifts #electronics #personalfinance #dollartrail"""

SLIDES = [
    '<div class=tag>Trail No. 074</div>\n<div class=hook style="font-size:100px">Spend $500 at Best Buy. <em>Best Buy keeps $12.82.</em></div>\n<div class=hook2>More than three out of every four dollars pay for the gadget itself.</div>\n<div class=mini style="margin-top:60px">Source: Best Buy Co., Inc. Form 10-K, fiscal 2026 (year ended Jan. 31, 2026; SEC filing). Split by company-wide shares of $41.7 billion in revenue (our math).</div>',
    stack([(77.52, R, "77.5%"), (18.28, Y, "18.3%"), (0.87, BL, ""), (0.81, P, ""), (2.56, T, "")],
          [("Cost of the products", "$387.59", R), ("Selling, general, admin", "$91.42", Y), ("Restructuring, impairments", "$4.33", BL), ("Income taxes", "$4.04", P), ("Net earnings", "$12.82", T)],
          "Shares of fiscal 2026 revenue, applied to $500. Interest, investment income and other add 20&cent;. Our math.",
          "Where $500<br>goes.", height=600),
    stop(1, 5, "Your $500", "$41.7B", "BEST BUY REVENUE &middot; FISCAL 2026",
         ["Up just <b>0.4%</b> from the year before. Comparable sales rose <b>0.5%</b>. Best Buy ended the year with <b>1,068</b> stores."],
         "Your $500 is a sliver of $41,691 million.", G),
    stop(2, 5, "The box itself", "$387.59", "COST OF SALES",
         ["The products Best Buy sold cost it <b>$32.3 billion</b>, 77.5% of revenue."],
         "That leaves a gross margin of 22.5% ($112.41 of your $500).", R),
    stop(3, 5, "The stores and the staff", "$91.42", "SELLING, GENERAL AND ADMINISTRATIVE",
         ["SG&amp;A came to <b>$7.6 billion</b>, 18.3% of revenue."],
         "Best Buy had about 82,000 employees in the U.S. and Canada.", Y),
    stop(4, 5, "Special charges", "$4.33", "RESTRUCTURING + IMPAIRMENTS",
         ["<b>$190 million</b> in restructuring, mainly store and labor changes and Best Buy Health, plus <b>$171 million</b> in impairments tied to Best Buy Health."],
         "That left $16.66 of operating income per $500 (our math).", BL),
    stop(5, 5, "What Best Buy keeps", "$12.82", "NET EARNINGS &middot; FISCAL 2026",
         ["Net earnings were <b>$1,069 million</b>, 2.6% of revenue. Income taxes took <b>$337 million</b> ($4.04)."],
         "16.66 + 0.20 other &minus; 4.04 taxes = 12.82 (our math).", T),
    '<div class=tag>Detour</div>\n<h2>What Best Buy sells in the U.S.</h2>\n<style>.cmp,.xax{gap:16px}.xax{font-size:20px;letter-spacing:0}</style>\n' + cmp([(47, "47%", True), (28, "28%", False), (11, "11%", False), (7, "7%", False), (6, "6%", False)],
        ["Computing + phones", "Consumer electronics", "Appliances", "Entertainment", "Services"]) + '\n<div class=mini style="margin-top:24px">Share of Domestic segment revenue, fiscal 2026. Other: 1%.</div>',
    '<div class=tag>End of the trail</div>\n<div class=hook style="font-size:88px">Spend $500 at Best Buy.<br><em>Best Buy keeps $12.82.</em></div>\n<div class=cta>Send this to the friend<br>who <em>always pays for the extended warranty.</em></div>\n<div class=src>' + DT_FOLLOW + '<br><br>Source: Best Buy Co., Inc. Annual Report on Form 10-K for fiscal 2026, the year ended Jan. 31, 2026 (SEC filing): consolidated statements of earnings, store count, employees and Domestic revenue mix. Per-$500 split: our math.</div>',
]
