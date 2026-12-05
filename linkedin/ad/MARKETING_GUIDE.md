# FinCoursa marketing: how designs are made

This is the working guide for the FinCoursa marketing chat. It covers adverts (WhatsApp / LinkedIn images),
email designs for Admin → Emails & Updates → Designs, and the captions that go with them.

## What a "design" is

One campaign = three things, kept together:

1. **WhatsApp / LinkedIn image**: 1080×1350 JPEG (portrait, shows large in WhatsApp), optional 1080×1080 square.
2. **Email design**: a 720px-wide email (hero image + live text + one button), saved as a **draft** in the
   `email_designs` table. It appears in Admin → Emails & Updates → **Designs**, where an admin previews it on
   computer and phone and clicks **Approve**.
3. **Caption**: the WhatsApp text sent with the image: one sentence at most, mainly a CTA with a tracked link
   (e.g. "Start Practising with complimentary CMT Level II sample questions: https://fincoursa.com/go/cmt-free-sample?v=whatsapp").
   No long or multi-paragraph captions; the image carries the message.

The image and caption are attached to the email design (`whatsapp_images`, `whatsapp_caption`), so the team can
download the image and copy the caption from the Designs page.

## Where things live

- **Advert sources**: this folder (`CMT2/linkedin/ad/`), branch `claude/dreamy-euler-w3p88y`.
  Each advert is an HTML page at 1080×1350 (e.g. `ad-higher-high.html`, `ad-community.html`, `ad-ppp3-portrait.html`).
  Rendered with Playwright (`render_wa_designs.js` renders the WhatsApp image for each design).
  Shared assets: `logo.png`, `bg.jpg`, `ppp-badge.png` (official CMT Association Participating Prep Provider badge).
- **Email builders**: `build_email3.py` (launch emails), `build_email_community.py`, `build_email_new_listing.py`.
- **Captions and copy**: `messages.md`.
- **Website**: repo `ajoxf/fincoursa_lms_2`, base branch `platform-foundation` (Next.js + Supabase, deploys on Vercel).
- **Storage** (public URLs): `https://ifmpyoebramjefhpxqjl.supabase.co/storage/v1/object/public/course-images/site/ads/`
  - email images: `.../site/ads/email/`
  - WhatsApp images: `.../site/ads/whatsapp/`
  - Upload with the Supabase storage API (`x-upsert: true`); bump a `?r=N` query on the URL when an image changes.
- **Database**: Supabase project `ifmpyoebramjefhpxqjl`, table `email_designs`
  (`id`, `name`, `description`, `default_subject`, `html`, `text_body`, `status` draft|approved|retired, `sort`,
  `whatsapp_images` jsonb `[{url,label}]`, `whatsapp_caption`).
  Email placeholders: `{{tag}}` (click tag), `{{note}}` / `{{note_text}}` (personal note), `{{unsubscribe_url}}`, `{{first_name}}`.

## How to make a new design

1. Agree the message and headline with the user (offer 3+ witty, trading-themed headline options).
2. Build the advert HTML at 1080×1350 in the house style (black background, lime `#d6fd3b`, Satoshi font, chart motif).
3. Render the WhatsApp image (1080×1350 JPEG, quality ~90) and show it to the user. Iterate.
4. Build the email: hero image (top of the advert, rendered ~1440px wide for a 720px slot), then live text,
   one lime button, fine print, footer and `{{unsubscribe_url}}`. Check it at 760px and 390px widths.
5. Upload images to storage. Save the email design as a **draft** with its WhatsApp image(s) and caption.
6. Tell the user: preview and Approve in Admin → Emails & Updates → Designs.
7. Commit the sources to this repo (never delete PDFs, JSON files or branches).

## Rules from the owner

- Simple, professional copy. Title Case for headings. Only use emoji when asked.
- Spell out "Chartered Market Technician (CMT)" at least once.
- Do not over-emphasise "50" (the free sample); call it complimentary sample questions.
- CTA for the free sample: "Start Practising"; sample link: `https://fincoursa.com/go/cmt-free-sample?v=<channel>`.
- CMT landing page: `https://fincoursa.com/cmt`.
- Show discount % when showing a discounted price.
- **CMT Association wording**: FinCoursa is a "CMT Association Participating Prep Provider". Never say official,
  authorised, accredited, endorsed or exclusive. Fine print:
  "FinCoursa is a CMT Association Participating Prep Provider. This does not imply endorsement, authorisation,
  accreditation or exclusivity by the CMT Association. CMT® and Chartered Market Technician® are trademarks of the CMT Association."
- The legal entity is "PRJ International" (no country after it).
- Test emails go to team@fincoursa.com only. Keep the user's personal email private.
- Ask before changing anything already approved or live.
- WhatsApp captions: no more than one sentence, mainly the CTA and a tracked link (`?v=<channel>`).
