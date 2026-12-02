import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from lib import *

ACCOUNT = 'dollartrail'
THEME = 'receipt'
TRAIL = '070'
FOLLOWING = '$10 of Hershey&rsquo;s sales'
SOURCES = ['https://www.sec.gov/Archives/edgar/data/0000047111/000162828026008586/hsy-20251231.htm']

CAPTION = """For every $10 Hershey took in from sales in 2025, it kept 76 cents. In 2024 it kept $1.98. The biggest change was cost of sales: $6.65 of every $10, up from $5.27.

Data: The Hershey Company Form 10-K for 2025 (SEC filing). Each figure is its share of $11.7 billion in net sales, applied to $10; our math. Net sales are what stores and distributors pay Hershey, not the shelf price.

Did you think candy was a bigger moneymaker than that?

#hersheys #chocolate #candy #stockingstuffers #personalfinance #dollartrail"""

SLIDES = [
    '<div class=tag>Trail No. 070</div>\n<div class=hook style="font-size:100px">$10 of Hershey&rsquo;s sales. <em>Hershey kept 76 cents.</em></div>\n<div class=hook2>A year earlier it kept $1.98.</div>\n<div class=mini style="margin-top:60px">Source: The Hershey Company Form 10-K, 2025 (SEC filing). Each figure = its share of $11.7 billion in 2025 net sales, applied to $10 (our math). Net sales = what stores and distributors pay Hershey, not the shelf price.</div>',
    stack([(66.45, R, "66.5%"), (21.22, Y, "21.2%"), (12.33, T, "12.3%")],
          [("Cost of sales", "$6.65", R), ("Selling &amp; admin", "$2.12", Y), ("Operating profit", "$1.23", T), ("Total", "$10.00", "transparent")],
          "Hershey 2025 cost of sales; selling, marketing and administrative expense plus business realignment costs; and operating profit, as shares of net sales. Rounded (our math).",
          "Where $10<br>goes.", height=700),
    stop(1, 4, "Hershey makes the sale", "$10.00", "NET SALES &middot; 2025",
         ["Hershey took in <b>$11.7 billion</b>, up from $11.2 billion. Its North American candy business was <b>$9.5 billion</b> of it."],
         "Prices rose about 6%. Volume fell about 1%.", G),
    stop(2, 4, "Making the candy", "$6.65", "COST OF SALES",
         ["Cost of sales jumped to <b>$7.8 billion</b> from $5.9 billion. That included $736.6 million in higher commodity costs and $491.0 million in mark-to-market losses on commodity hedges."],
         "Per $10 of sales, it went from $5.27 to $6.65.", R),
    stop(3, 4, "Selling it", "$2.12", "SELLING, MARKETING, ADMIN + REALIGNMENT",
         ["Selling, marketing and administrative costs were <b>$2.46 billion</b> ($2.10). Business realignment added $20.6 million ($0.02)."],
         "That leaves $1.23 of operating profit per $10.", Y),
    stop(4, 4, "What Hershey keeps", "$0.76", "NET INCOME &middot; 2025",
         ["Interest took <b>$0.16</b>, other expenses <b>$0.03</b> and taxes <b>$0.28</b>. Net income: <b>$883.3 million</b>."],
         "1.23 &minus; 0.16 &minus; 0.03 &minus; 0.28 = 0.76 (our math).", T),
    '<div class=tag>Detour</div>\n<h2>What Hershey kept per $10 of sales</h2>\n' + cmp([(1.98, "$1.98", False), (0.76, "$0.76", True)],
        ["2024", "2025"]) + '\n<div class=mini style="margin-top:24px">&ldquo;Gross margin was 33.5% in 2025 compared with 47.3% in 2024, a decrease of approximately 1,380 basis points.&rdquo; Hershey&rsquo;s reasons: higher commodity and tariff costs, mark-to-market hedge losses and lower volume.</div>',
    '<div class=tag>End of the trail</div>\n<div class=hook style="font-size:88px">$10 of Hershey&rsquo;s sales.<br><em>Hershey keeps 76 cents.</em></div>\n<div class=cta>Send this to the friend<br>who <em>raids the stocking first.</em></div>\n<div class=src>' + DT_FOLLOW + '<br><br>Source: The Hershey Company Annual Report on Form 10-K for the fiscal year ended Dec. 31, 2025 (SEC filing): consolidated statements of income, results of operations and segment net sales. Per-$10 figures: our math.</div>',
]
