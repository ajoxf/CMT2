"""Happy Holidays 2026 email: hero (top of the advert) + live text + one button; stored as an email design."""
U = "https://ifmpyoebramjefhpxqjl.supabase.co/storage/v1/object/public/course-images/site/ads/email"
REV = 1
LIME = "#d6fd3b"
FONT = "font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Helvetica Neue',Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased"
def T(size, color="#ffffff", weight="400", lh=None, extra=""):
    return f"{FONT};font-size:{size}px;line-height:{lh or round(size*1.45)}px;color:{color};font-weight:{weight};{extra}"
STYLE = """<style>
@media only screen and (max-width:620px) {
  .px { padding-left:20px !important; padding-right:20px !important; }
  .sub { font-size:22px !important; line-height:29px !important; }
  .lead { font-size:16px !important; line-height:25px !important; }
}
</style>"""
home = "https://fincoursa.com/?utm_source=email&amp;utm_medium=email&amp;utm_campaign=happy-holidays-2026&amp;utm_content={{tag}}"
px = 'class="px" style="padding-left:36px;padding-right:36px'
title = "Happy Holidays from FinCoursa"
html = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"><meta http-equiv="X-UA-Compatible" content="IE=edge"><meta name="viewport" content="width=device-width,initial-scale=1.0"><title>{title}</title>{STYLE}</head>
<body style="margin:0;padding:0;background-color:#000000">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;color:#000000">May your holidays be calm and your charts trend clean. Thank you for learning with us this year.</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#000000" style="background-color:#000000"><tr><td align="center">
<table role="presentation" width="720" cellpadding="0" cellspacing="0" border="0" bgcolor="#000000" style="width:100%;max-width:720px;background-color:#000000">
<tr><td><a href="{home}" target="_blank" style="display:block"><img src="{U}/hero-holidays.jpg?r={REV}" width="720" alt="Happy Holidays from FinCoursa" border="0" style="display:block;width:100%;max-width:720px;height:auto;border:0"></a></td></tr>
{{{{note}}}}<tr><td {px};padding-top:4px" align="center"><p class="sub" style="margin:0;{T(26, "#ffffff", "700", 34, "letter-spacing:-0.4px")}">May Your Holidays Be <span style="color:{LIME}">Calm</span><br>and Your Charts Trend <span style="color:{LIME}">Clean</span></p></td></tr>
<tr><td {px};padding-top:18px" align="center"><p class="lead" style="margin:0;{T(17, "#cfcfcf", "400", 27)}">Thank you for learning with us this year. May 2027 bring higher highs, steady trends and every goal within reach.</p></td></tr>
<tr><td {px};padding-top:28px" align="center"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td align="center" bgcolor="{LIME}" style="background-color:{LIME};border-radius:999px"><a href="{home}" target="_blank" style="display:block;padding:16px 40px;{T(17, "#0a0a0a", "700", 22, "text-decoration:none")}">See You in 2027 &rarr;</a></td></tr></table></td></tr>
<tr><td {px};padding-top:32px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="border-top:1px solid #262626;font-size:0;line-height:0;height:1px">&nbsp;</td></tr></table></td></tr>
<tr><td {px};padding-top:18px;padding-bottom:8px"><p style="margin:0;{T(13, "#a3a3a3", "400", 20)}">FinCoursa &middot; <a href="{home}" style="color:{LIME};text-decoration:underline">fincoursa.com</a> &middot; Questions? Reply to this email.</p></td></tr>
<tr><td {px};padding-top:6px;padding-bottom:30px"><p style="margin:0;{T(12, "#8a8a8a", "400", 18)}">You are receiving this because you asked to hear about FinCoursa. <a href="{{{{unsubscribe_url}}}}" style="color:#8a8a8a;text-decoration:underline">Unsubscribe</a></p></td></tr>
</table></td></tr></table></body></html>"""
text = """Happy Holidays from FinCoursa

{{note_text}}

May your holidays be calm and your charts trend clean.

Thank you for learning with us this year. May 2027 bring higher highs, steady trends and every goal within reach.

See you in 2027: https://fincoursa.com/?utm_source=email&utm_medium=email&utm_campaign=happy-holidays-2026&utm_content={{tag}}

Questions? Reply to this email.
Unsubscribe: {{unsubscribe_url}}"""
open("email/email-holidays.html", "w").write(html)
open("email/email-holidays.txt", "w").write(text)
print("email ok", len(html))
