"""Email design: Live Masterclass, Chart Analysis & Technical Indicators (Dean Rogers, CMT). Hero image + live text."""
U = "https://ifmpyoebramjefhpxqjl.supabase.co/storage/v1/object/public/course-images/site/ads/email"
REV = 1
LIME = "#d6fd3b"
FONT = "font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Helvetica Neue',Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased"
def T(size, color="#ffffff", weight="400", lh=None, extra=""):
    return f"{FONT};font-size:{size}px;line-height:{lh or round(size*1.45)}px;color:{color};font-weight:{weight};{extra}"
course = "https://fincoursa.com/courses/chart-analysis-technical-indicators-masterclass?utm_source=email&amp;utm_medium=email&amp;utm_campaign=masterclass-chart-analysis&amp;utm_content={{tag}}"
home = "https://fincoursa.com/?utm_source=email&amp;utm_medium=email&amp;utm_campaign=masterclass-chart-analysis&amp;utm_content={{tag}}"
px = 'class="px" style="padding-left:40px;padding-right:40px'
STYLE = "<style>@media only screen and (max-width:620px){ .px{padding-left:20px !important;padding-right:20px !important;} .lead{font-size:18px !important;line-height:27px !important;} .col{max-width:100% !important;width:100% !important;} .gap{padding-right:0 !important;} .price{font-size:40px !important;line-height:44px !important;} }</style>"
b = "<strong style='color:#ffffff;font-weight:600'>"
def item(bold, rest):
    return (f'<tr><td width="22" valign="top" style="padding-top:9px"><div style="width:9px;height:9px;border-radius:5px;background-color:{LIME};font-size:0;line-height:0">&nbsp;</div></td>'
            f'<td style="padding:0 0 10px 0;{T(16, "#cfcfcf", "400", 26)}">{b}{bold}</strong> {rest}</td></tr>')
ITEMS = "".join(item(*x) for x in [("Live sessions", "with Q&amp;A"), ("Aligned", "to CMT Level I"), ("Recordings", "on FinCoursa"), ("Study community", "on WhatsApp for continued learning")])
def col(width, inner, gap=True):
    g = 'class="gap" style="padding-right:12px;padding-bottom:12px"' if gap else 'style="padding-right:0;padding-bottom:12px"'
    return (f'<!--[if mso]><td width="{width}" valign="top"><![endif]--><div class="col" style="display:inline-block;width:100%;max-width:{width}px;vertical-align:top">'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td {g}>{inner}</td></tr></table></div><!--[if mso]></td><![endif]-->')
WHEN = (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="#111111" style="background-color:#111111;border:1px solid #2e2e2e;border-radius:16px;padding:20px 20px 20px 22px">'
        f'<p style="margin:0;{T(11, LIME, "700", 15, "letter-spacing:1.4px;text-transform:uppercase")}">Live online</p>'
        f'<p style="margin:6px 0 0 0;{T(22, "#ffffff", "700", 28)}">22 &amp; 23 January 2027</p>'
        f'<p style="margin:8px 0 0 0;{T(14, "#bdbdbd", "400", 21)}">7:00 pm IST &middot; 5:30 pm GST<br>1:30 pm UK &middot; 8:30 am ET<br>3 hours each day</p></td></tr></table>')
PRICE = (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="{LIME}" style="background-color:{LIME};border-radius:16px;padding:20px 20px 20px 22px">'
         f'<p style="margin:0;{T(11, "#3a4a00", "700", 15, "letter-spacing:1.4px;text-transform:uppercase")}">Two-day masterclass</p>'
         f'<p class="price" style="margin:6px 0 0 0;{T(46, "#0a0a0a", "800", 50, "letter-spacing:-1.8px")}">$199</p>'
         f'<p style="margin:8px 0 0 0;{T(14, "#3a4a00", "500", 21)}">Both live sessions, the recordings and the study community.</p></td></tr></table>')
ROW = ('<!--[if mso]><table role="presentation" width="640" cellpadding="0" cellspacing="0" border="0"><tr><![endif]-->'
       + col(320, WHEN) + col(320, PRICE, gap=False) + '<!--[if mso]></tr></table><![endif]-->')
html = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"><meta http-equiv="X-UA-Compatible" content="IE=edge"><meta name="viewport" content="width=device-width,initial-scale=1.0"><title>Live Masterclass: Chart Analysis &amp; Technical Indicators with Dean Rogers, CMT</title>{STYLE}</head>
<body style="margin:0;padding:0;background-color:#000000">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;color:#000000">A two-day live masterclass with Dean Rogers, CMT. 22 &amp; 23 January 2027, $199.</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#000000" style="background-color:#000000"><tr><td align="center">
<table role="presentation" width="720" cellpadding="0" cellspacing="0" border="0" bgcolor="#000000" style="width:100%;max-width:720px;background-color:#000000">
<tr><td><a href="{course}" target="_blank" style="display:block"><img src="{U}/hero-masterclass.jpg?r={REV}" width="720" alt="Live Masterclass: Chart Analysis &amp; Technical Indicators with Dean Rogers, CMT" border="0" style="display:block;width:100%;max-width:720px;height:auto;border:0"></a></td></tr>
{{{{note}}}}<tr><td {px};padding-top:22px"><p class="lead" style="margin:0;{T(19, "#d4d4d4", "400", 29)}">Join {b}Dean Rogers, CMT</strong>, President of Kase &amp; Company, for a two-day live masterclass on reading price charts and applying technical indicators, aligned to the Chartered Market Technician (CMT) Level I curriculum.</p></td></tr>
<tr><td {px};padding-top:26px"><p style="margin:0 0 12px 0;{T(12, LIME, "700", 16, "letter-spacing:1.6px;text-transform:uppercase")}">What's Included</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{ITEMS}</table></td></tr>
<tr><td {px};padding-top:8px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td width="4" bgcolor="{LIME}" style="background-color:{LIME};border-radius:2px;font-size:0;line-height:0">&nbsp;</td><td style="padding-left:14px"><p style="margin:0;{T(11, LIME, "700", 15, "letter-spacing:1.4px;text-transform:uppercase")}">Bonus section</p><p style="margin:4px 0 0 0;{T(17, "#ffffff", "600", 24)}">The Fibonacci Sequence and the Golden Ratio</p></td></tr></table></td></tr>
<tr><td {px};padding-top:28px;font-size:0;line-height:0">{ROW}</td></tr>
<tr><td {px};padding-top:16px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td align="center" bgcolor="{LIME}" style="background-color:{LIME};border-radius:999px"><a href="{course}" target="_blank" style="display:block;padding:17px 10px;{T(18, "#0a0a0a", "700", 24, "text-decoration:none")}">Register Now &rarr;</a></td></tr></table></td></tr>
<tr><td {px};padding-top:26px"><p style="margin:0;{T(12, "#737373", "400", 18)}">FinCoursa is a CMT Association Participating Prep Provider. This does not imply endorsement, authorisation, accreditation or exclusivity by the CMT Association. CMT&reg; and Chartered Market Technician&reg; are trademarks of the CMT Association.</p></td></tr>
<tr><td {px};padding-top:14px;padding-bottom:8px"><p style="margin:0;{T(13, "#a3a3a3", "400", 20)}">FinCoursa &middot; <a href="{home}" style="color:{LIME};text-decoration:underline">fincoursa.com</a> &middot; Questions? Reply to this email.</p></td></tr>
<tr><td {px};padding-top:6px;padding-bottom:30px"><p style="margin:0;{T(12, "#8a8a8a", "400", 18)}">You are receiving this because you asked to hear about FinCoursa. <a href="{{{{unsubscribe_url}}}}" style="color:#8a8a8a;text-decoration:underline">Unsubscribe</a></p></td></tr>
</table></td></tr></table></body></html>"""
text = """Live Masterclass: Chart Analysis & Technical Indicators

{{note_text}}

Join Dean Rogers, CMT, President of Kase & Company, for a two-day live masterclass on reading price charts and applying technical indicators, aligned to the Chartered Market Technician (CMT) Level I curriculum.

What's included
- Live sessions with Q&A
- Aligned to CMT Level I
- Recordings on FinCoursa
- Study community on WhatsApp for continued learning
Bonus section: The Fibonacci Sequence and the Golden Ratio

Live online: 22 & 23 January 2027
7:00 pm IST / 5:30 pm GST / 1:30 pm UK / 8:30 am ET, 3 hours each day

$199

Register: https://fincoursa.com/courses/chart-analysis-technical-indicators-masterclass?utm_source=email&utm_medium=email&utm_campaign=masterclass-chart-analysis&utm_content={{tag}}

FinCoursa is a CMT Association Participating Prep Provider. This does not imply endorsement, authorisation, accreditation or exclusivity by the CMT Association. CMT(R) and Chartered Market Technician(R) are trademarks of the CMT Association.
Questions? Reply to this email.
Unsubscribe: {{unsubscribe_url}}"""
open("email/email-masterclass.html", "w").write(html)
open("email/email-masterclass.txt", "w").write(text)
print("email ok", len(html))
