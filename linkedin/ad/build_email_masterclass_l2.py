"""Email design: Level 2 masterclass (light theme). Built from the Level 1 builder with Level 2 content and an inverted palette."""
src = open("build_email_masterclass.py").read()
def sub(a, b, n=None):
    global src
    c = src.count(a)
    assert c >= 1 and (n is None or c == n), (a[:70], c)
    src = src.replace(a, b)
# ---- content ----
sub("REV = 11", "REV = 5")
sub("chart-analysis-technical-indicators-masterclass?utm", "chart-analysis-technical-indicators-masterclass-l2?utm")
sub("utm_campaign=masterclass-chart-analysis&", "utm_campaign=masterclass-chart-analysis-l2&")
sub("hero-masterclass.jpg", "hero-masterclass-l2.jpg")
sub('("Aligned", "to CMT Level 1")', '("Aligned", "to CMT Level 2")')
sub("22 &amp; 23 January 2027", "29 &amp; 30 January 2027")
sub("22 & 23 January 2027", "29 & 30 January 2027")
sub("$199", "$239")
sub("Level 1 curriculum", "Level 2 curriculum")
sub("Live Masterclass: Chart Analysis", "Level 2 Live Masterclass: Chart Analysis")
i = src.index("COVER = ("); j = src.index("ROW = (")
src = src[:i] + '''COVER = ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
         + topic("CMT Level 2 section", "Chart Pattern Analysis", pts=("Classical Chart Patterns", "Candlestick Patterns in the Real World", "Candlestick Analysis in the Real World", "Point-and-Figure Pattern Analysis"))
         + topic("CMT Level 2 section", "Technical Indicators", pts=("Momentum and Indicator Interpretation Part 1", "Momentum and Indicator Interpretation Part 2", "Volume Weighted Average Price", "Practical Applications of Bollinger Bands")) + '</table>')
''' + src[j:]
a = src.index("What we cover\nChart Pattern Analysis (CMT Level 1 section)"); b = src.index("Live online: 29 & 30")
src = src[:a] + """What we cover
Chart Pattern Analysis (CMT Level 2 section)
- Classical Chart Patterns
- Candlestick Patterns in the Real World
- Candlestick Analysis in the Real World
- Point-and-Figure Pattern Analysis
Technical Indicators (CMT Level 2 section)
- Momentum and Indicator Interpretation Part 1
- Momentum and Indicator Interpretation Part 2
- Volume Weighted Average Price
- Practical Applications of Bollinger Bands

""" + src[b:]
sub("- Aligned to CMT Level 1\n", "- Aligned to CMT Level 2\n")
sub('open("email/email-masterclass.html", "w")', 'open("email/email-masterclass-l2.html", "w")')
sub('open("email/email-masterclass.txt", "w")', 'open("email/email-masterclass-l2.txt", "w")')
# ---- light palette ----
sub('T(11, LIME', 'T(11, OLIVE'); sub('T(12, LIME', 'T(12, OLIVE')
sub('<span style="color:{LIME}">&#8226;</span>', '<span style="color:{OLIVE}">&#8226;</span>')
sub('style="color:{LIME};text-decoration:underline">fincoursa.com', 'style="color:{OLIVE};text-decoration:underline">fincoursa.com')
sub('LIME = "#d6fd3b"', 'LIME = "#d6fd3b"\nOLIVE = "#4d6200"')
sub("#ffffff", "@INK@"); sub("#000000", "#ffffff"); sub("@INK@", "#0a0a0a")
for a_, b_ in [("#d4d4d4", "#333333"), ("#cfcfcf", "#3d3d3d"), ("#bdbdbd", "#4a4a4a"), ("#111111", "#f4f5ef"), ("#2e2e2e", "#e1e3da"), ("#a3a3a3", "#666666"), ("#737373", "#777777"), ("#8a8a8a", "#777777")]:
    if a_ in src: sub(a_, b_)
exec(src)
