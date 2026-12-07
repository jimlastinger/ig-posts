import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'dollartrail'
TRAIL = '075'
FOLLOWING = '$50 of Mattel toys'
SOURCES = ['https://www.sec.gov/Archives/edgar/data/63276/000162828026006840/matq42025earningsrelease.htm']

CAPTION = """For every $50 stores paid Mattel for toys in 2025, Mattel kept $3.72. Making the toys took $25.64. And Hot Wheels brought in more than Barbie did.

Data: Mattel, Inc. fourth-quarter and full-year 2025 results (SEC filing, Feb. 2026). Each figure is its share of $5.35 billion in net sales, applied to $50; our math. Net sales are what retailers pay Mattel after discounts, not the shelf price.

Barbie or Hot Wheels: which one was on your list as a kid?

#mattel #barbie #hotwheels #christmasgifts #personalfinance #dollartrail"""

SLIDES = [
    '<div class=tag>Trail No. 075</div>\n<div class=hook style="font-size:100px">$50 of Mattel toys. <em>Mattel keeps $3.72.</em></div>\n<div class=hook2>Half the money goes into making the toys.</div>\n<div class=mini style="margin-top:60px">Source: Mattel, Inc. Q4 and full-year 2025 results (SEC filing, Feb. 2026). Each figure = its share of $5.35 billion in 2025 net sales, applied to $50 (our math). Net sales = what retailers pay Mattel after discounts, not the shelf price.</div>',
    stack([(51.28, R, "51.3%"), (9.76, Y, "9.8%"), (28.75, BL, "28.7%"), (10.22, T, "10.2%")],
          [("Making the toys", "$25.64", R), ("Ads + promotion", "$4.88", Y), ("Other selling, admin", "$14.37", BL), ("Operating income", "$5.11", T), ("Total", "$50.00", "transparent")],
          "Mattel 2025 cost of sales, advertising and promotion, other selling and administrative expenses, and operating income, as shares of net sales. Rounded (our math).",
          "Where $50<br>goes.", height=700),
    stop(1, 5, "Mattel makes the sale", "$50.00", "NET SALES &middot; 2025",
         ["Mattel took in <b>$5.35 billion</b>, down from $5.38 billion. North America was <b>$3.0 billion</b> of it, down 5%."],
         "Mattel invoiced $6.08 billion before trade discounts and other allowances.", G),
    stop(2, 5, "Making the toys", "$25.64", "COST OF SALES",
         ["Cost of sales rose to <b>$2.74 billion</b> from $2.65 billion. Gross margin fell to <b>48.7%</b> from 50.8%."],
         "Mattel pointed to tariffs, higher discounts, inflation and exchange rates.", R),
    stop(3, 5, "Getting kids to want them", "$4.88", "ADVERTISING AND PROMOTION",
         ["Mattel spent <b>$522.0 million</b> on advertising and promotion, up from $507.3 million."],
         "Almost a dime of every dollar in sales goes to ads.", Y),
    stop(4, 5, "Everything else", "$14.37", "OTHER SELLING AND ADMINISTRATIVE",
         ["Other selling and administrative expenses were <b>$1.54 billion</b>."],
         "That leaves $5.11 of operating income per $50.", BL),
    stop(5, 5, "What Mattel keeps", "$3.72", "NET INCOME &middot; 2025",
         ["Net income was <b>$397.6 million</b>, down from $541.8 million in 2024."],
         "5.11 &minus; 0.69 net interest &minus; 0.12 other &minus; 0.84 taxes + 0.26 equity investments = 3.72 (our math).", T),
    '<div class=tag>Detour</div>\n<h2>Hot Wheels beat Barbie</h2>\n<style>.xax{font-size:20px;letter-spacing:0}</style>\n' + cmp([(1749.7, "$1.75B", True), (1204.1, "$1.20B", False), (622.3, "$0.62B", False)],
        ["Hot Wheels +11%", "Barbie &minus;11%", "Fisher-Price &minus;11%"]) + '\n<div class=mini style="margin-top:24px">Worldwide gross billings (amounts invoiced to customers) by brand, 2025, and change from 2024. All other brands: $2.50 billion.</div>',
    '<div class=tag>End of the trail</div>\n<div class=hook style="font-size:88px">$50 of Mattel toys.<br><em>Mattel keeps $3.72.</em></div>\n<div class=cta>Send this to the friend<br>who <em>still has their Hot Wheels.</em></div>\n<div class=src>' + DT_FOLLOW + '<br><br>Source: Mattel Reports Fourth Quarter and Full Year 2025 Financial Results (Feb. 10, 2026; SEC filing): consolidated statements of operations, gross billings by brand, North America net sales. Per-$50 figures: our math.</div>',
]
