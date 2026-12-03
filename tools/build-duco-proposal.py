"""One-time generator: builds the Duco proposal from the AWIW proposal export.

Run once to produce src/proposals/duco.html from src/proposals/awiw-1.html, so the Duco
proposal uses exactly the same structure, components and interactions as the AWIW one at
/proposals/AWIW/1/, with Duco's content in place of AWIW's.

src/proposals/duco.html is the source of truth from here on: edit that file, not this script.
This script is kept as a record of what changed between the two proposals, and it will
overwrite duco.html if it is run again.

    python3 -I tools/build-duco-proposal.py
"""
# interactions are identical and only the content changes.
import json, re, sys

SRC = '/home/user/Website-Developement/src/proposals/awiw-1.html'
OUT = '/home/user/Website-Developement/src/proposals/duco.html'

shell = open(SRC, encoding='utf-8').read()

def block(kind):
    m = re.search(r'<script type="__bundler/%s">(.*?)</script>' % kind, shell, re.S)
    if not m: sys.exit('missing block ' + kind)
    return m

mman, mtpl = block('manifest'), block('template')
manifest = json.loads(mman.group(1))
t = json.loads(mtpl.group(1))
print('template chars', len(t), '| assets', len(manifest))

problems = []
def rep(old, new, n=1):
    c = t.count(old)
    if c != n:
        problems.append('PLAIN x%d (want %d): %s' % (c, n, old[:110].replace('\n', ' ')))
        return
    globals()['t'] = t.replace(old, new)
def rx(pat, new, n=1, flags=re.S):
    c = len(re.findall(pat, t, flags))
    if c != n:
        problems.append('REGEX x%d (want %d): %s' % (c, n, pat[:110]))
        return
    globals()['t'] = re.sub(pat, lambda m: new, t, flags=flags)

ISSUE = '2026-12-01'
DATE_LONG = '1 December 2026'
VALID_LONG = '31 December 2026'
VALID_SHORT = '31 Dec 2026'

# ---------------------------------------------------------------- 1. cover
# Duco has no logo file in the repository yet, so the lockup uses a typographic wordmark.
WORDMARK = ('<span style="font-weight:600;font-size:40px;line-height:1;letter-spacing:-.03em;'
            'color:#131136;display:block;">Duco</span>')
RAILMARK = ('<span style="font-weight:600;font-size:34px;line-height:1;letter-spacing:-.03em;'
            'color:#131136;display:block;">Duco</span>')
rx(r'<img src="410a4ecf-00f9-40ee-807f-7270649ca2f2" alt="Australian Women in Wine" style="height:44px[^"]*">', WORDMARK)
rx(r'<img src="410a4ecf-00f9-40ee-807f-7270649ca2f2" alt="Australian Women in Wine" style="width:100%[^"]*">', RAILMARK)

rep('A website built to grow <span style="color:#6B4E91;">Australian Women in Wine.</span>',
    'A website that shows what <span style="color:#6B4E91;">Duco’s engineers know.</span>')
rep('A custom-designed website for AWIW, planned by marketers and built by our in-house team to be found on Google and in AI search.',
    'A new website for Duco, planned by marketers and built by our in-house team, so IT leaders can find Duco’s specialist expertise on Google and in AI search.')
rep('Nine pages on WordPress, with your existing copy placed and formatted, one permanent home for the National Symposium, and redirects so the years of history on your current website keep working. Launch in approximately 3 weeks of build time, once the proposal is signed and final copy and images are approved.',
    'Twenty-two pages on WordPress, organised around what Duco helps with and how Duco works with clients, with dedicated pages for Essential Eight, Endpoint Foundation and ServiceNow Domain Separation, and redirects so the pages people already find keep working. Launch in approximately 3 to 4 weeks of build time, once the proposal is signed and final copy and images are approved.')

# dates and proposal number
rep('3 November 2026', DATE_LONG)
rep('3 December 2026', VALID_LONG)
rep('PG-WEB-2026-001 · Valid until 3 Dec 2026', 'PG-WEB-2026-002 · Valid until ' + VALID_SHORT, 1)
rep('PROPOSAL PG-WEB-2026-001 · VALID UNTIL 3 DECEMBER 2026', 'PROPOSAL PG-WEB-2026-002 · VALID UNTIL 31 DECEMBER 2026')
rep("'Proposal PG-WEB-2026-001: Australian Women in Wine'", "'Proposal PG-WEB-2026-002: Duco'")
rep("'PG-WEB-2026-001'", "'PG-WEB-2026-002'")
rep("subject = 'Proposal accepted: PG-WEB-2026-001, Australian Women in Wine'", "subject = 'Proposal accepted: PG-WEB-2026-002, Duco'")

# ---------------------------------------------------------------- 2. thank you
rep('Thank you for the opportunity to provide this proposal for a new Australian Women in Wine website.',
    'Thank you for the opportunity to provide this proposal for a new Duco website.')
rep("The following pages contain information on who we are, how we'll build your website and our interpretation of our discussion of your needs.",
    "The following pages set out how we’ll build it and our interpretation of our discussions about what Duco needs. We have provided some options for your consideration.")
rep('We have provided some options for your consideration. Our goal is to support your organisation as if we are your internal marketing team, we simply don\'t sit in your office. “When you win, we win.”',
    'As your outsourced marketing team, we already know Duco well, from your marketing action plan through to your Essential Eight, Endpoint Foundation and ServiceNow content, and this website brings that work together in one place. Our goal is to support your business as if we are your internal marketing team, we simply don’t sit in your office. “When you win, we win.”')

# ---------------------------------------------------------------- 3. objective
OBJ = [
    ('Built for the people you need to reach', 'Clear routes from the home page for event-goers, members, volunteers, partners and media.',
     'Clear paths for the people who buy from Duco', 'Routes from the home page for IT managers, CIOs, ServiceNow platform owners and MSPs, organised by what Duco helps with and how Duco works with you.'),
    ('A design as considered as your brand', 'A custom design for AWIW, from a moodboard and two homepage concepts, with two design review rounds.',
     'A design that follows the Duco brand', 'Light and white-led, with Duco’s blue and grey in the hero, your current icons and your brand guidelines throughout, plus an animated Duco logo as an option.'),
    ('Works on every device', 'Designed mobile first and tested on real phones, tablets and desktops before launch.',
     'Specialist expertise front and centre', 'Dedicated pages for Essential Eight, Endpoint Foundation and ServiceNow Domain Separation, so buyers see depth, not a list of services.'),
    ('Easy for your team to update', 'Built on WordPress, with recorded training videos your team can watch whenever they need them.',
     'Found on Google and in AI search', 'Question-led page structure, schema and an Essential Eight content hub, set up for SEO, GEO and AEO from day one.'),
    ('A Symposium page that works every year', 'One permanent page for the National Symposium: tickets and program before the event, highlights and partner thanks after it.',
     'Proof that builds trust', 'Client logos, partner logos, testimonials and case studies (named only with each client’s permission), plus an FAQ on the home page.'),
    ('Accessible and secure', 'Built to WCAG 2.2 AA accessibility, with security updates, backups and monitoring on the care plan.',
     'Secure, accessible and easy to update', 'Built to WCAG 2.2 AA on WordPress, with recorded training videos for your team and security updates on the care plan.'),
]
for oldh, oldb, newh, newb in OBJ:
    rep('>' + oldh + '</b>', '>' + newh + '</b>')
    rep('>' + oldb + '</span>', '>' + newb + '</span>')

# ---------------------------------------------------------------- 4. why our websites are different
rep('<span>Planned around your audiences and the actions you want them to take</span>',
    '<span>Planned around Duco’s buyers and the actions you want them to take</span>')
rep('<span>Clear routes for event-goers, members, partners and media</span>',
    '<span>Clear routes for IT leaders, platform owners and partners</span>')
rep('<span>Set up to support your newsletter, events and partner programs</span>',
    '<span>Set up to support your LinkedIn, email, events and webinars</span>')
rep('Our AI and digital team sets the website up for search from the start, including the AI tools more people now use to find organisations like AWIW.',
    'Our AI and digital team sets the website up for search from the start, including the AI tools more people now use to shortlist IT providers.')
rep('<span>Optimised for performance: fast load times, mobile first, images compressed</span>',
    '<span>Performance: fast load times, mobile first, images compressed</span>')
rep('Structuring content to directly answer the questions members, partners and media ask.',
    'Structuring content to directly answer the questions IT leaders ask, like what the Essential Eight requires and where Intune fits.')

# ---------------------------------------------------------------- 5. recommendation
rep('Growth website, <span style="color:#6B4E91;">{{ recDesign }} design, with Care</span>',
    'Authority website, <span style="color:#6B4E91;">template design, with Care</span>')
rep('RECOMMENDED FOR AWIW', 'RECOMMENDED FOR DUCO')
rep('WHY THIS FITS AWIW', 'WHY THIS FITS DUCO')
rep('letter-spacing:-.02em;line-height:1;">Growth</span>', 'letter-spacing:-.02em;line-height:1;">Authority</span>')
rep('9 pages · WordPress · {{ recDesign }} design', '22 pages · WordPress · template design')
rep('<span>Approximately 3 weeks of build time, once the proposal is signed and final copy and images are approved</span>',
    '<span>Approximately 3 to 4 weeks of build time, once the proposal is signed and final copy and images are approved</span>')
rep('>Growth fits the new structure</b>', '>Authority fits the structure</b>')
rep("Seven menu pages, a privacy policy and a news article template sit inside Growth's 6 to 10 pages, with SEO and AI visibility set up and redirects from your current website included.",
    "Duco’s new menu has eight solution areas plus specialist pages, which needs more than Growth’s 10 pages. Authority covers up to 20, and we’ve included the two extra pages Duco needs (Our clients and Airia) in the price, with SEO and AI visibility set up and redirects included.")
rep(">Branded, because AWIW's brand is already strong</b>", '>Template design, because the Duco brand is already defined</b>')
rep("We style our framework to the AWIW logo, colours and type. It's faster and keeps budget on content, so the new Symposium page is live well before 2027 registrations open.",
    "We style our framework to Duco’s logo, colours, icons and guidelines. It’s faster and keeps the budget on the specialist pages that win work.")
rep('>Care keeps it current, without extra work</b>', '>Care keeps it current</b>')
rep('Plugin, theme and security updates, a monthly report and up to 45 minutes of small changes each month.</span></div></div>',
    'Plugin, theme and security updates, backups, a monthly report and small changes each month. For a cyber security business, an unpatched website isn’t an option.</span></div></div>')
# fourth point: shown only with includeGrowthSupport in AWIW; for Duco it is always shown.
rep('<sc-if value="{{ showGrowthRec }}" hint-placeholder-val="{{ true }}">', '')
rep('>Website growth for the first 90 days</b>', '>Your marketing package keeps it growing</b>')
rep("Four hours a month of SEO, GEO and AEO content after launch, so AWIW becomes the source search and AI tools quote. Month-to-month, 30 days' notice.</span></div></div></sc-if>",
    'After launch, website content can come out of Duco’s existing 20-hour monthly marketing package, starting with the Essential Eight articles (Intune, Maturity Level 2, Autopilot and LAPS). If you want more momentum, Ongoing Support adds dedicated website hours.</span></div></div>')
# the custom-design alternative point is not offered to Duco
rx(r'<sc-if value="\{\{ recCustom \}\}".*?</sc-if>', '')

# ---------------------------------------------------------------- 6. sitemap
rep('Nine pages, <span style="color:#6B4E91;">one clear structure</span>',
    'Twenty-two pages, <span style="color:#6B4E91;">one clear structure</span>')
rep('The new site keeps the structure the team already knows. Join Now becomes Get involved, a real Contact page is added, and a privacy policy sits in the footer. Every news post and media release uses one article template.',
    'The new site follows the structure we’ve agreed with you: Solutions split into What we help with and How we work with you, then Industries, Testimonials, Insights, About Duco, Careers and Contact. Specialist pages sit under the service they belong to, and every insight and case study uses one article template.')
rep('AWIW supplies the copy for each page, based on your existing website. We place it into the new design, format it for the web with headings, links and meta titles and descriptions, and flag anything that needs your attention.',
    'Duco supplies the copy for each page, starting from your current website and the material we’ve already developed together (Essential Eight, Endpoint Foundation, Domain Separation). We place it into the new design, format it for the web with headings, links and meta titles and descriptions, and flag anything that needs your attention. Technical pages are reviewed by your subject matter experts before launch.')
rep('If you would like us to review and update the copy for SEO, GEO and AEO, we have included this as an optional item in the investment.',
    'If you’d like us to write or rework the copy for SEO, GEO and AEO, we’ve included this as an optional item in the investment.')

# ---------------------------------------------------------------- 7. process
rep('Four stages, <span style="color:#6B4E91;">approximately three weeks</span>',
    'Four stages, <span style="color:#6B4E91;">approximately 3 to 4 weeks</span>')
rep("Timing starts once we have signed agreement to proceed, final approved copy and images. Purple Giraffe will provide updates across the stages identified below. The timeline pauses while we wait on AWIW's feedback or approvals.",
    'Timing starts once we have signed agreement to proceed, final approved copy and images. Purple Giraffe will provide updates across the stages identified below. The timeline pauses while we wait on Duco’s feedback or approvals.')
# stage 1
rep('<li>Kickoff call with your team to confirm goals, audiences, pages and timing around the 2027 Symposium</li>',
    '<li>Kickoff call with Jason and the team to confirm goals, buyers, pages and timing</li>')
rep('<li>Access to your hosting provider, domain and current website</li>',
    '<li>Access to your hosting provider, domain and current website</li>')
rep('<b style="font-weight:600;">From AWIW:</b> Access details, your copy, images and brand assets, and one contact for feedback.',
    '<b style="font-weight:600;">From Duco:</b> Access details, your copy, images and brand assets (logo files, icons, and the logo animation file if you have one), and one contact for feedback.')
# stage 2
rep('<li>Moodboard and two homepage concepts</li>', '<li>Our framework styled to the Duco brand, following your brand guidelines</li>')
rep('<li>Design system and page templates for every page type</li>',
    '<li>Page templates for every page type: home, service, specialist, article, listing and contact</li>')
rep('<li>Two design review rounds before we build</li>',
    '<li>Light and white-led, with Duco’s blue and grey in the top fold and lighter blues marking each section</li>')
rep('<b style="font-weight:600;">From AWIW:</b> Feedback within 2 business days per review round.',
    '<b style="font-weight:600;">From Duco:</b> Feedback within 2 business days.')
# stage 3
rep('<li>Nine pages built on WordPress from the approved design, including the news article template</li>',
    '<li>Twenty-two pages built on WordPress from the approved design, including the article template</li>')
rep('<li>Schema, forms and tracking set up</li>',
    '<li>Schema (Organization, Service, FAQPage and Article), forms and tracking set up</li>')
rep('<li>One round of feedback on the working website</li>', '<li>Two rounds of feedback on the working website</li>')
rep('<b style="font-weight:600;">From AWIW:</b> Review of the working website. Optional: our SEO, GEO and AEO copy review.',
    '<b style="font-weight:600;">From Duco:</b> Review of the working website, and technical review of the Essential Eight, Endpoint Foundation and Domain Separation pages by your subject matter experts.')
# stage 4
rep('<b style="font-weight:600;">From AWIW:</b> Sign-off to go live.', '<b style="font-weight:600;">From Duco:</b> Sign-off to go live.')
# invoiced amounts: 25 / 25 / 35 / 15 per cent of $6,500
rep('$875 on the $3,500 package', '$1,625 on the $6,500 package', 2)
rep('$1,225 on the $3,500 package', '$2,275 on the $6,500 package')
rep('$525 on the $3,500 package', '$975 on the $6,500 package')
rep('<span style="font-size:12px;padding:4px 10px;border-radius:999px;background:rgba(107,78,145,.12);color:#6B4E91;">About 1 week of build time</span></div><h3 style="margin:0;font-weight:600;font-size:21px;color:#2E1A47;">Build and content</h3>',
    '<span style="font-size:12px;padding:4px 10px;border-radius:999px;background:rgba(107,78,145,.12);color:#6B4E91;">About 1.5 to 2 weeks of build time</span></div><h3 style="margin:0;font-weight:600;font-size:21px;color:#2E1A47;">Build and content</h3>')
# full scope
rep("<li>Planning around AWIW's objectives, so the website works visually and in its content</li>",
    '<li>Planning around Duco’s objectives, so the website works visually and in its content</li>')
rep('<li>Your current branding applied throughout</li>', '<li>Duco branding and icons applied throughout, following your brand guidelines</li>')
rep('<li>Quick links to your main areas: attend, get involved, partner and research</li>',
    '<li>Quick links to your main areas: What we help with, How we work with you, Insights and Contact</li>')
rep('<li>WordPress, so your team can update pages, news and events through a simple login</li>',
    '<li>WordPress, so your team can update pages and insights through a simple login</li>')
rep('<li>Newsletter sign-up connected to your mailing platform</li>', '<li>Enquiry forms routed to the right person at Duco</li>')
rep('<li>Social links, click to call on mobile, and accessibility to WCAG 2.2 AA</li>',
    '<li>LinkedIn in the footer, click to call on mobile, and accessibility to WCAG 2.2 AA</li>')
rep('<li>Your copy placed on all nine pages</li>', '<li>Your copy placed on all 22 pages</li>')

# ---------------------------------------------------------------- 8. why Purple Giraffe
# Chloé's card becomes Alice's. There is no photo of Alice in the repository, so her card uses initials.
rx(r'<img src="data:image/jpeg;base64,[A-Za-z0-9+/=]+" alt="Chloé James"[^>]*>',
   '<span aria-hidden="true" style="width:110px;height:130px;border-radius:16px;flex:none;border:1px solid rgba(46,26,71,.08);background:#F3F0F7;color:#6B4E91;font-weight:600;font-size:34px;display:grid;place-items:center;">AF</span>')
rep('<b style="font-weight:600;font-size:20px;">Chloé James</b><span style="font-size:14px;color:#6E6380;">Marketing Consultant</span>',
    '<b style="font-weight:600;font-size:20px;">Alice Fulton-Sherriff</b><span style="font-size:14px;color:#6E6380;">Marketing Consultant</span>')
rx(r'Chloé is a communications professional.*?businesses she works with\.',
   'Alice is a marketing professional with more than a decade of experience helping businesses grow their reach, across industries including tourism, hospitality, wine, finance, healthcare, construction and trades, and IT. She already works closely with Duco, and her expertise spans digital marketing, paid and organic social, content, events and business development, including SEO, AEO, and Google and Meta Ads.')

# ---------------------------------------------------------------- 9. nothing gets lost
rep("Years of award winners, media releases and links from partner websites sit on your current website's addresses. Every address is reviewed with you: it moves to its new home with a permanent redirect, or, where a page may no longer be needed, we agree together whether to move it into the new design or retire it. It's the least glamorous part of the project, and we put the most care into it.",
    'Duco’s current website already has pages that Google indexes and partners link to: your solution pages, case studies and articles. Every address is reviewed with you: it moves to its new home with a permanent redirect, or, where a page may no longer be needed, we agree together whether to move it into the new design or retire it. It’s the least glamorous part of the project, and we put the most care into it.')
ROW = ('<div style="display:flex;justify-content:space-between;gap:16px;padding:16px 20px;border-bottom:1px solid rgba(46,26,71,.06);'
       'transition:background .25s;" style-hover="background:rgba(46,26,71,.03);">'
       '<span style="color:#3D3449;">%s</span><span style="color:%s;">%s</span></div>')
LAST = ('<div style="display:flex;justify-content:space-between;gap:16px;padding:16px 20px;transition:background .25s;" '
        'style-hover="background:rgba(46,26,71,.03);"><span style="color:#3D3449;">%s</span><span style="color:%s;">%s</span></div>')
GREEN, PURPLE = '#1F7A55', '#6B4E91'
REDIRECTS = [
    ('/solutions/managed-it-services/', GREEN, '→ /solutions/managed-it/'),
    ('/solutions/cloud-platform/', GREEN, '→ /solutions/cloud/'),
    ('/solutions/servicenow-consultancy/', GREEN, '→ /solutions/servicenow/'),
    ('/solutions/staff-augmentation/', GREEN, '→ /solutions/resource-augmentation/'),
    ('/solutions/airia-enterprise-ai-consultancy/', GREEN, '→ /solutions/data-and-ai/airia/'),
    ('/outputs/ and /outputs/&lt;post&gt;/', GREEN, '→ /insights/'),
    ('/case-studies/', GREEN, '→ /testimonials/'),
    ('/why-duco/', GREEN, '→ /about/'),
    ('/about/ and /contact/', GREEN, 'kept · same URL'),
    ('/contact/careers/', GREEN, '→ /careers/'),
]
rows = ''.join(ROW % r for r in REDIRECTS) + LAST % ('other pages and posts', PURPLE, 'reviewed with you · move or retire')
HEADROW = ('<div style="display:flex;justify-content:space-between;padding:14px 20px;border-bottom:1px solid '
           'rgba(46,26,71,.08);color:#6E6380;font-size:11px;"><span>REDIRECT MAP \u00B7 PREVIEW</span><span>301</span></div>')
rx(r'<div style="display:flex;justify-content:space-between;padding:14px 20px;border-bottom:1px solid rgba\(46,26,71,\.08\);color:#6E6380;font-size:11px;"><span>REDIRECT MAP · PREVIEW</span><span>301</span></div>.*?</div>\s*</div>\s*</section>',
   HEADROW + rows + '</div></div></section>')

# ---------------------------------------------------------------- 10. investment
rep('FIRST-CLIENT PRICE', 'CASE STUDY PARTNER PRICE')
rep('<span style="font-weight:600;font-size:22px;color:#2E1A47;">Growth website, custom design</span><span style="font-size:14px;color:#6E6380;">9 pages · WordPress · approximately 3 weeks of build time</span>',
    '<span style="font-weight:600;font-size:22px;color:#2E1A47;">Authority website, template design</span><span style="font-size:14px;color:#6E6380;">22 pages · WordPress · approximately 3 to 4 weeks of build time</span>')
rep('Regular price <s>$6,250</s>', 'Regular price <s>$7,950</s>')
rep('letter-spacing:-.03em;color:#2E1A47;">$3,500</span>', 'letter-spacing:-.03em;color:#2E1A47;">$6,500</span>')
rx(r'AWIW is the first client on our new, enhance.{0,200}?</p>',
   'We’d like to feature Duco’s new website as a Purple Giraffe case study, so we’re offering this build at $6,500 instead of $7,950. It includes the two pages above the Authority limit of 20 (Our clients and Airia).</p>')
rep('A set number of hours each month for SEO, GEO and AEO content, conversion testing and reporting, so the website keeps bringing in members, partners and attendees. Month-to-month with 30 days\' notice.',
    'Website content can come out of your existing 20-hour monthly marketing package. Choose a plan below only if you want dedicated website hours on top, for SEO, GEO and AEO content, conversion testing and reporting. Month-to-month with 30 days’ notice.')
rep('Build time · approximately 3 weeks, after sign-off', 'Build time · approximately 3 to 4 weeks, after sign-off')
rep("All prices are in Australian dollars and exclude GST unless shown otherwise. Third-party running costs (like domains and premium plugins) are paid directly by you. To start, we'll need access to your hosting account or hosting provider. ",
    'All prices are in Australian dollars and exclude GST unless shown otherwise. Third-party running costs (like domains and premium plugins) are paid directly by you, as is the Maison Neue web font licence if it is used. To start, we’ll need access to your hosting account or hosting provider. ')
rep('When it helps AWIW:', 'When it helps Duco:')

# ---------------------------------------------------------------- 11. terms
rep('Two design review rounds, plus one round on the working site. Extra rounds are $370 (ex gst) each.',
    'Two rounds of feedback on the working site. Extra rounds are $370 (ex gst) each.')
rep('Approximately 3 weeks of build time, starting once the proposal is signed and final copy and images are approved. The timeline pauses while we wait on feedback or approvals.',
    'Approximately 3 to 4 weeks of build time, starting once the proposal is signed and final copy and images are approved. The timeline pauses while we wait on feedback or approvals.')
rep('AWIW supplies the copy and images. We place and format them, and flag anything that needs your attention.',
    'Duco supplies the copy and images. We place and format them, and flag anything that needs your attention. Technical claims (for example Essential Eight scope) are confirmed by your subject matter experts before launch.')
TILE = ('<div style="background:#FFFFFF;padding:26px;display:grid;gap:8px;align-content:start;transition:background .3s;" '
        'style-hover="background:#FFFFFF;"><b style="font-weight:600;">%s</b>'
        '<span style="font-size:14px;color:#5E5470;">%s</span></div>')
CASE_TILE = TILE % ('Case study', 'The case study partner price includes permission for Purple Giraffe to feature the Duco website as a case study, with Duco approving the case study content before it’s published.')
rep('<b style="font-weight:600;">Training and handover</b><span style="font-size:14px;color:#5E5470;">Recorded training videos for your team, and every login and account handed over at launch.</span></div>',
    '<b style="font-weight:600;">Training and handover</b><span style="font-size:14px;color:#5E5470;">Recorded training videos for your team, and every login and account handed over at launch.</span></div>' + CASE_TILE)

# ---------------------------------------------------------------- 12. accept
rep("<span style=\"font-size:16px;\">Sign and return the terms and conditions we've sent you.</span>",
    '<span style="font-size:16px;">We add the website project to your existing agreement with Purple Giraffe, signed September 2026.</span>')
rep('<span style="font-size:16px;">We book your kickoff call with the board.</span>',
    '<span style="font-size:16px;">We book your kickoff call with Jason and the team.</span>')

# ---------------------------------------------------------------- 13. disclaimer
rep('<li>All branding, images and video for the website</li>',
    '<li>All branding, images and video for the website, including logo files in vector format and your current icon set</li><li>The logo animation file, if one exists, for the animated header and home page graphic</li>')
rep('Indicative, so check current pricing: domain about $15 to $30 a year; premium plugins, budget $0 to $200 a month. Card fees depend on your payment gateway.',
    'Indicative, so check current pricing: domain about $15 to $30 a year; premium plugins, budget $0 to $200 a month; Maison Neue web font licence, if used, quoted by the foundry. Card fees depend on your payment gateway.')

# ================================================================ script block
# 14. Duco's 22 pages, following Alice Fulton-Sherriff's structure email of 30 November 2026.
DUCO_PAGES = """const PAGES = [
  { n: 'Home', slug: '/', tag: 'Rebuild', b: ['IT services in Adelaide, and across Australia, said in one line', 'Two routes: What we help with, How we work with you', 'Client and partner logos, testimonial highlights', 'FAQ for IT leaders, with FAQPage schema'] },
  { n: 'Cyber security', slug: '/solutions/cyber-security/', tag: 'Rebuild', b: ['Advisory and governance: risk and maturity assessments, security review and roadmap', 'Framework alignment: Essential Eight and SMB1001', 'Managed security: Duco SOC and MDR with Arctic Wolf, managed risk, security awareness, concierge service', 'CISO service, and a Start with your devices link to Endpoint Foundation'] },
  { n: 'Essential Eight', slug: '/solutions/cyber-security/essential-eight/', tag: 'New', b: ['What the Essential Eight is, and what each maturity level asks for', 'Where Intune and Endpoint Foundation fit, and where their scope stops', 'Hub for the articles on Intune, Maturity Level 2, Autopilot and LAPS'] },
  { n: 'Endpoint Foundation', slug: '/solutions/managed-it/endpoint-foundation/', tag: 'New', b: ['Duco\\u2019s productised Intune deployment, explained plainly', 'What is included, what you need to provide, how long it takes', 'Case study proof, with client permission'] },
  { n: 'Cloud, Azure and M365', slug: '/solutions/cloud/', tag: 'Rebuild', b: ['Cloud assessments and advisory', 'Migration, optimisation and FinOps discovery', 'Managed infrastructure and MSA support', 'M365 services, including SharePoint'] },
  { n: 'ServiceNow', slug: '/solutions/servicenow/', tag: 'Rebuild', b: ['ServiceNow as a Service: one managed platform on subscription, for SMBs', 'Implementation, advisory, platform reviews and roadmaps', 'Modules: ITSM, CRM, field services, operations, asset management, AI and automation'] },
  { n: 'Domain Separation', slug: '/solutions/servicenow/domain-separation/', tag: 'New', b: ['Who needs it: multi-entity organisations, government and MSPs', 'Why the domain design has to come before CSM, HRSD, FSM or SecOps', 'How Duco approaches it'] },
  { n: 'Data and AI', slug: '/solutions/data-and-ai/', tag: 'Rebuild', b: ['AI advisory and readiness assessment', 'Use case workshops, fast-start builds and agent implementation', 'Data standardisation, AI monitoring and enterprise support', 'Link to the Airia partner page'] },
  { n: 'Airia', slug: '/solutions/data-and-ai/airia/', tag: 'Rebuild', b: ['Duco and Airia: what the partnership gives clients', 'How Duco implements and supports Airia', 'Enquiry form'] },
  { n: 'Managed IT services', slug: '/solutions/managed-it/', tag: 'Rebuild', b: ['Endpoints and devices: patching, Intune and Autopilot, hardware, deskside support', 'Identity and access with Microsoft Entra ID', 'Infrastructure, networks, monitoring, backup and recovery'] },
  { n: 'ICT professional services', slug: '/solutions/professional-services/', tag: 'New', b: ['Project work: M365 and SharePoint, devices, networks and infrastructure', 'ICT roadmaps and strategy', 'Cyber security projects'] },
  { n: 'Resource augmentation', slug: '/solutions/resource-augmentation/', tag: 'Replaces Staff augmentation', b: ['Short and long-term engagements', 'Microsoft, cloud, ServiceNow, cyber and infrastructure specialists', 'Support desk, solution architects, senior project managers, cleared ICT resources'] },
  { n: 'Strategic advisory', slug: '/solutions/strategic-advisory/', tag: 'New', b: ['One hub for Duco\\u2019s advisory offers', 'ICT roadmaps, CISO service, ServiceNow strategy, AI readiness'] },
  { n: 'Industries', slug: '/industries/', tag: 'New', b: ['Government, MSPs, professional services and enterprise', 'What Duco does for each, with links to the right services'] },
  { n: 'Testimonials', slug: '/testimonials/', tag: 'Rebuild', b: ['Video and written testimonials', 'Case studies, named only with client permission'] },
  { n: 'Our clients', slug: '/clients/', tag: 'New', b: ['Current client logos, grouped by industry', 'Links to case studies where clients have approved them'] },
  { n: 'Insights', slug: '/insights/', tag: 'Replaces Outputs', b: ['Articles, news and case studies in one filterable list', 'Named authors from the Duco team'] },
  { n: 'Article', slug: '/insights/<post-name>/', tag: 'New', b: ['One template for articles, news and case studies', 'Author, date, featured image and share links', 'Related posts, with Article schema'] },
  { n: 'About Duco', slug: '/about/', tag: 'Rebuild', b: ['Duco\\u2019s story, built in Adelaide', 'The team, with Person schema', 'Partner logos section, also on the home page'] },
  { n: 'Careers', slug: '/careers/', tag: 'Rebuild', b: ['Why join Duco', 'Current roles'] },
  { n: 'Contact', slug: '/contact/', tag: 'Rebuild', b: ['Current contact details and enquiry form', 'LinkedIn link'] },
  { n: 'Privacy policy', slug: '/privacy/ (linked in the footer)', tag: 'Tidy', b: ['What is collected and why', 'Linked from every form'] }
];"""
rx(r'const PAGES = \[.*?\n\];', DUCO_PAGES)

# 15. Drop the website-audit data that belonged to the other proposal, and everything that reads it.
rx(r'const SEV = \{.*?\nconst PAGES = \[', 'const PAGES = [')
rx(r'\n    const dial = \(\(\) => \{.*?\n    \}\)\(\);', '')
rx(r'\n    const issues = ISSUES\.map\(.*?\n    \}\)\);', '')
for name in ['scoreRows', 'tabs', 'sevChips', 'areaChips', 'aiChecks', 'vy', 'bars', 'yearText', 'fixes', 'fixesDone']:
    rx(r'\n    const %s = [^\n]*' % name, '')
rx(r'\n    const spots = k => [^\n]*', '')
rx(r'\n    const q = s\.q\.trim\(\)\.toLowerCase\(\);', '')
rx(r'\n      dial, navItems,', '\n      navItems,')
rx(r'\n      scoreRows, tabs, tab0[^\n]*', '')
rx(r'\n      spots0: spots\(0\)[^\n]*', '')
rx(r'\n      sevChips, areaChips, issues, issueCount[^\n]*', '')
rx(r'\n      q: s\.q, setQ: [^\n]*', '')
rx(r'\n      filterCrit: [^\n]*', '')
rx(r'\n      aiChecks, bars, yearText,', '')
rx(r'\n      fixes, fixesDone: [^\n]*', '')
rx(r'\n      mapOpts: \[[^\n]*', '')
rx(r'\n  toggleFix\(i\) \{[^\n]*', '')

# 16. Defaults: Authority, template design, Care, keep current hosting, no ongoing support.
rep("design: props.recommendedDesign ?? 'custom', pkg: 'growth', sprint: false, care: 'none', host: 'own',",
    "design: props.recommendedDesign ?? 'branded', pkg: 'authority', sprint: false, care: 'care', host: 'own',")
rep("&quot;recommendedDesign&quot;:{&quot;editor&quot;:&quot;enum&quot;,&quot;options&quot;:[&quot;branded&quot;,&quot;custom&quot;],&quot;default&quot;:&quot;custom&quot;",
    "&quot;recommendedDesign&quot;:{&quot;editor&quot;:&quot;enum&quot;,&quot;options&quot;:[&quot;branded&quot;,&quot;custom&quot;],&quot;default&quot;:&quot;branded&quot;")
# The case study partner price replaces the list price for Authority on our template design.
rep("const base = pk.id === 'growth' && s.design === 'custom' ? 3500 : pk.price[s.design];",
    "const base = pk.id === 'authority' && s.design === 'branded' ? 6500 : pk.price[s.design];")

# 17. Extras: add the animated Duco logo, and rewrite the explanations for Duco.
rep("  { id: 'adsLanding', name: 'Paid ads landing page', price: 740, qty: true },",
    "  { id: 'logoAnimation', name: 'Animated Duco logo (header and home page hero)', price: 1480, qty: false },\n  { id: 'adsLanding', name: 'Paid ads landing page', price: 740, qty: true },")
rx(r"  copyReview: \{ unit: 'per hour', rec: true, what: '[^']*', why: '[^']*' \},",
   "  copyReview: { unit: 'per hour', rec: true, what: 'We review your existing copy so search engines and AI tools can understand and quote it: clear headings, the questions people ask answered directly, keywords and internal links.', why: 'Your service pages compete with established Adelaide IT providers. A review makes sure pages like Managed IT services, Essential Eight and Domain Separation answer the questions buyers search for, so Google and AI tools can quote them. We confirm the hours with you before starting.' },\n  logoAnimation: { unit: 'one-off', rec: false, what: 'Your animated Duco logo in the header, plus the home page hero graphic that lights up, built so it stays fast and respects reduced-motion settings.', why: 'Jason asked for it. If Duco already has the animation as a Lottie, SVG or video file, the cost may be lower, and we confirm that once we have seen the file.' },")
rx(r"  extraPage: \{ unit: 'per page', rec: false, what: '[^']*', why: '[^']*' \},",
   "  extraPage: { unit: 'per page', rec: false, what: 'A new page beyond the 22 in your package, built on one of your approved page templates. We write the copy and build and check the page. A page that needs its own new layout also needs a custom template.', why: 'For example an SMB1001 page, a page for each industry, or a page for each ServiceNow module, if you do not have copy for them.' },")
rx(r"  extraPageCopy: \{ unit: 'per page', rec: false, what: '[^']*', why: '[^']*' \},",
   "  extraPageCopy: { unit: 'per page', rec: false, what: 'A new page beyond the 22 in your package, using copy you supply, built on one of your approved page templates.', why: 'The same as an extra page, when your team already has the words.' },")
rx(r"  extraReview: \{ unit: 'per round', rec: false, what: '[^']*', why: '[^']*' \},",
   "  extraReview: { unit: 'per round', rec: false, what: 'One more round of feedback and changes, on top of the two rounds on the working site included in your package.', why: 'Useful if several people at Duco need to sign off, for example technical reviewers for the specialist pages.' },")
rx(r"  customTemplate: \{ unit: 'per template'.*?Symposium\.' \},",
   "  customTemplate: { unit: 'per template', rec: false, what: 'A new custom-designed page layout, on top of the page templates included in your package.', why: 'If a page needs its own layout, for example a comparison table for Endpoint Foundation scope, or a Domain Separation explainer.' },")
rx(r"  adsLanding: \{ unit: 'per page', rec: false, what: '[^']*', why: '[^']*' \},",
   "  adsLanding: { unit: 'per page', rec: false, what: 'A landing page built for a paid ad campaign, with its own form and tracking. It sits on your new website as its own page, so there is no extra hosting or domain to buy. Ad spend is separate and paid by you.', why: 'If you run Google or LinkedIn ads, for example for Endpoint Foundation or a webinar, a focused page usually converts better than a general one.' },")
rx(r"  customWP: \{ unit: 'per feature', rec: false, what: '[^']*', why: '[^']*' \}",
   "  customWP: { unit: 'per feature', rec: false, what: 'Custom WordPress functionality beyond what standard plugins do. Priced for a typical small feature; larger features are quoted first.', why: 'For example a filterable case study and insights library, or an events and webinar listing.' }")
rep("why: 'Already included in your package.'", "why: 'Already included in your package.'")
rep("'More momentum, with testing to turn visits into sign-ups.'", "'More momentum, with testing to turn visits into enquiries.'")

# 18. Wider team: Alice now sits in the project team.
rep("['Alice Fulton-Sherriff','Marketing Consultant'],", "")
rep("'Meet the wider team (16)'", "'Meet the wider team (15)'")

# 19. PDF: Duco's own builder.
rep("window.AWIWPDF(sel)", "window.DUCOPDF(sel)")
rep("if (window.AWIWPDF)", "if (window.DUCOPDF)")
rep("sc.src = '/proposals/AWIW/1/pdf/awiw-pdf.js';", "sc.src = '/proposals/DUCO/pdf/duco-pdf.js';")
rep("const sel = { pkg: { name: 'Growth website, custom design', regular: 6250, price: c.base }",
    "const sel = { pkg: { name: 'Authority website, template design', regular: 7950, price: c.base }, proposalId: 'PG-WEB-2026-002', issueDate: '" + DATE_LONG + "', validUntil: '" + VALID_LONG + "'")

# 20. Anything left that names the other client.
rep("'AWIW website proposal'", "'Duco website proposal'")
t = t.replace('Australian Women in Wine', 'Duco').replace('AWIW', 'Duco')
t = t.replace('awiw-pg-fixes', 'duco-pg-fixes').replace('__awiwVS', '__ducoVS')


# 21. Wording and rounding fixes for Duco.
rep("pkgLine: c.pk.name + ', ' + (s.design === 'branded' ? 'Branded' : 'Custom'),",
    "pkgLine: c.pk.name + ', ' + (s.design === 'branded' ? 'template' : 'custom'),")
# GST on $229 a month is $22.90, so these figures need cents when they have them.
rep("const gst = n => Math.round(n * 0.1);",
    "const gst = n => Math.round(n * 10) / 100;\n    const fmtc = n => '$' + n.toLocaleString('en-AU', { minimumFractionDigits: Math.round(n * 100) % 100 ? 2 : 0, maximumFractionDigits: 2 });")
rep("oneGst: fmt(gst(c.oneOff)), oneInc: fmt(c.oneOff + gst(c.oneOff)),",
    "oneGst: fmtc(gst(c.oneOff)), oneInc: fmtc(c.oneOff + gst(c.oneOff)),")
rep("monGst: fmt(gst(c.monthly)), monInc: fmt(c.monthly + gst(c.monthly)),",
    "monGst: fmtc(gst(c.monthly)), monInc: fmtc(c.monthly + gst(c.monthly)),")
# GA4 and Tag Manager are included in Authority, so the standalone item is hidden.
rep("a.id === 'ga4gtm' && s.pkg === 'growth'", "a.id === 'ga4gtm' && s.pkg === 'authority'")
# The logo animation Jason asked for belongs near the top of the extras.
rep("  { id: 'logoAnimation', name: 'Animated Duco logo (header and home page hero)', price: 1480, qty: false },\n  { id: 'adsLanding'", "  { id: 'adsLanding'")
rep("  { id: 'copyReview', name: 'Copy review for SEO, GEO and AEO (hours)', price: 185, qty: true },",
    "  { id: 'copyReview', name: 'Copy review for SEO, GEO and AEO (hours)', price: 185, qty: true },\n  { id: 'logoAnimation', name: 'Animated Duco logo (header and home page hero)', price: 1480, qty: false },")


# 22. Sitemap tiles start collapsed, showing the page name only, and open on hover or keyboard
# focus. The detail sits in an absolutely positioned panel, so opening one tile does not push
# the rest of the grid around. On touch screens, where there is no hover, every tile stays open.
CARD_OLD = ('<div data-spot="" style="border-radius:22px;border:1px solid rgba(46,26,71,.08);padding:24px;'
            'display:grid;gap:12px;align-content:start;background:#FFFFFF;transition:transform .4s cubic-bezier(.2,.7,.2,1),'
            'border-color .4s;" style-hover="transform:translateY(-4px);border-color:rgba(107,78,145,.45);">')
CARD_NEW = CARD_OLD.replace('<div data-spot=""', '<div data-spot="" data-pagecard="" tabindex="0"')
rep(CARD_OLD, CARD_NEW)
DETAIL_OLD = ('<span style="font-size:12px;color:#6B4E91;">{{ pg.slug }}</span>\n'
              '            <ul style="margin:0;padding-left:16px;font-size:14px;color:#3D3449;display:grid;gap:4px;">\n'
              '              <sc-for list="{{ pg.b }}" as="li" hint-placeholder-count="3"><li>{{ li }}</li></sc-for>\n'
              '            </ul>')
DETAIL_NEW = ('<div data-pagedetail="">\n'
              '              <span style="font-size:12px;color:#6B4E91;">{{ pg.slug }}</span>\n'
              '              <ul style="margin:0;padding-left:16px;font-size:14px;color:#3D3449;display:grid;gap:4px;">\n'
              '                <sc-for list="{{ pg.b }}" as="li" hint-placeholder-count="3"><li>{{ li }}</li></sc-for>\n'
              '              </ul>\n'
              '            </div>')
rep(DETAIL_OLD, DETAIL_NEW)

PAGECARD_CSS = """[data-pagecard]{position:relative;cursor:default}
[data-pagecard]:hover,[data-pagecard]:focus-visible,[data-pagecard]:focus-within{z-index:5}
[data-pagecard]:hover,[data-pagecard]:focus-within{border-bottom-left-radius:0!important;border-bottom-right-radius:0!important}
[data-pagedetail]{position:absolute;left:-1px;right:-1px;top:100%;display:grid;gap:12px;padding:0 24px 22px;background:#FFFFFF;border:1px solid rgba(107,78,145,.45);border-top:0;border-radius:0 0 22px 22px;box-shadow:0 30px 60px -30px rgba(46,26,71,.5);opacity:0;visibility:hidden;transform:translateY(-8px);transition:opacity .25s ease,transform .25s ease,visibility .25s;pointer-events:none}
[data-pagecard]:hover [data-pagedetail],[data-pagecard]:focus-visible [data-pagedetail],[data-pagecard]:focus-within [data-pagedetail]{opacity:1;visibility:visible;transform:none;pointer-events:auto}
@media (hover:none){[data-pagecard]:hover{border-bottom-left-radius:22px!important;border-bottom-right-radius:22px!important}[data-pagedetail]{position:static;opacity:1;visibility:visible;transform:none;pointer-events:auto;border:0;padding:0;box-shadow:none}}
@media (prefers-reduced-motion:reduce){[data-pagedetail]{transition:none}}
@media print{[data-pagedetail]{position:static;opacity:1;visibility:visible;transform:none;border:0;padding:0;box-shadow:none}}
"""
rep('@keyframes fadeUp{', PAGECARD_CSS + '@keyframes fadeUp{')


# ============================================================================
# 23. Phased model, at full rate card, instead of a discounted Authority.
#
#     Phase one: Growth website, template design (10 pages, $4,950) plus five
#     extra pages written and built by us ($1,850) = $6,800 ex GST for 15 pages.
#     Phase two: the remaining seven pages at $370 each, $2,590, after launch.
#     Purple Giraffe writes the copy, which is what the Growth and Authority
#     packages include, and which keeps the timeline in our hands.
# ============================================================================

# ---- cover
rep('Twenty-two pages on WordPress, organised around what Duco helps with and how Duco works with clients, with dedicated pages for Essential Eight, Endpoint Foundation and ServiceNow Domain Separation, and redirects so the pages people already find keep working. Launch in approximately 3 to 4 weeks of build time, once the proposal is signed and final copy and images are approved.',
    'Fifteen pages on WordPress at launch, organised around what Duco helps with and how Duco works with clients, with dedicated pages for Essential Eight and Endpoint Foundation. We write the copy. Seven more pages follow in phase two, when the client approvals they depend on are in place. Launch in approximately 2 to 3 weeks of build time, once the proposal is signed and your brand assets are approved.')

# ---- objective cards that phase one changes
rep('>Specialist expertise front and centre</b>', '>Specialist expertise front and centre</b>')
rep('Dedicated pages for Essential Eight, Endpoint Foundation and ServiceNow Domain Separation, so buyers see depth, not a list of services.',
    'Dedicated pages for Essential Eight and Endpoint Foundation from launch, so buyers see depth, not a list of services. Domain Separation and Airia follow in phase two.')
rep('Client logos, partner logos, testimonials and case studies (named only with each client’s permission), plus an FAQ on the home page.',
    'An FAQ and testimonial highlights on the home page from launch, then the Testimonials and Our clients pages in phase two, once each client has approved being named.')

# ---- recommendation
rep('Authority website, <span style="color:#6B4E91;">template design, with Care</span>',
    'Growth website, <span style="color:#6B4E91;">template design, in two phases</span>')
rep('letter-spacing:-.02em;line-height:1;">Authority</span>', 'letter-spacing:-.02em;line-height:1;">Growth</span>')
rep('22 pages · WordPress · template design', '15 pages at launch · WordPress · template design')
rep('<span>Approximately 3 to 4 weeks of build time, once the proposal is signed and final copy and images are approved</span>',
    '<span>Approximately 2 to 3 weeks of build time, once the proposal is signed and your brand assets are approved</span>')
rep('>Authority fits the structure</b>', '>Fifteen pages now, seven when you’re ready</b>')
rep('Duco’s new menu has eight solution areas plus specialist pages, which needs more than Growth’s 10 pages. Authority covers up to 20, and we’ve included the two extra pages Duco needs (Our clients and Airia) in the price, with SEO and AI visibility set up and redirects included.',
    'The structure we agreed comes to 22 pages. Fifteen can go live now. The other seven wait on approvals that are not in place yet, including the client names for Testimonials and Our clients. Splitting the build puts the pages that win work live first, and keeps phase one inside your budget at our standard rates, with no discount to unwind later.')
rep('>Template design, because the Duco brand is already defined</b>', '>We write the copy, so the timeline is ours</b>')
rep('We style our framework to Duco’s logo, colours, icons and guidelines. It’s faster and keeps the budget on the specialist pages that win work.',
    'Twenty-two pages of Essential Eight, Domain Separation and FinOps copy is a large writing job, and your engineers are busy. We write it from your current site, the material we have already developed with you, and a keyword plan for each page. Your subject matter experts review the technical pages before launch.')
rep('>Care keeps it current</b>', '>Template design, because the Duco brand is already defined</b>')
rep('Plugin, theme and security updates, backups, a monthly report and small changes each month. For a cyber security business, an unpatched website isn’t an option.',
    'We style our framework to Duco’s logo, colours, icons and guidelines. It is faster than a bespoke design, and it keeps the budget on the pages that win work.')
rep('>Your marketing package keeps it growing</b>', '>Care keeps it safe, your retainer keeps it growing</b>')
rep('After launch, website content can come out of Duco’s existing 20-hour monthly marketing package, starting with the Essential Eight articles (Intune, Maturity Level 2, Autopilot and LAPS). If you want more momentum, Ongoing Support adds dedicated website hours.',
    'Care covers plugin, theme and security updates, backups and a monthly report. For a cyber security business, an unpatched website is not an option. After launch, phase two and the Essential Eight articles (Intune, Maturity Level 2, Autopilot and LAPS) can come out of your existing 20 hours a month.')

# ---- sitemap heading and intro
rep('Twenty-two pages, <span style="color:#6B4E91;">one clear structure</span>',
    'Fifteen pages now, <span style="color:#6B4E91;">seven when you’re ready</span>')
rep('The new site follows the structure we’ve agreed with you: Solutions split into What we help with and How we work with you, then Industries, Testimonials, Insights, About Duco, Careers and Contact. Specialist pages sit under the service they belong to, and every insight and case study uses one article template.',
    'The structure is the one we agreed with you: Solutions split into What we help with and How we work with you, then Industries, Testimonials, Insights, About Duco, Careers and Contact. Phase one builds the pages that carry a sales conversation and have search demand behind them. Phase two adds the rest at $370 a page, when you are ready.')

# ---- your copy panel
rep('<b style="font-weight:600;font-size:18px;color:#2E1A47;">Your copy</b>', '<b style="font-weight:600;font-size:18px;color:#2E1A47;">We write the copy</b>')
rep('Duco supplies the copy for each page, starting from your current website and the material we’ve already developed together (Essential Eight, Endpoint Foundation, Domain Separation). We place it into the new design, format it for the web with headings, links and meta titles and descriptions, and flag anything that needs your attention. Technical pages are reviewed by your subject matter experts before launch.',
    'We write the copy for all fifteen pages, from your current website, the Essential Eight, Endpoint Foundation and ServiceNow material we have already developed with you, and a keyword plan for each page. Your subject matter experts review the technical pages, and nothing goes live without your approval.')
rep('If you’d like us to write or rework the copy for SEO, GEO and AEO, we’ve included this as an optional item in the investment.',
    'You supply the brand assets: logo files in vector format, your current icon set, photography, and the wording for your privacy policy.')

# ---- process: stages and amounts
rep('<b style="font-weight:600;">From Duco:</b> Access details, your copy, images and brand assets (logo files, icons, and the logo animation file if you have one), and one contact for feedback.',
    '<b style="font-weight:600;">From Duco:</b> Access details, brand assets (logo files, icons, and the logo animation file if you have one), your existing material for us to write from, and one contact for feedback.')
rep('<li>Twenty-two pages built on WordPress from the approved design, including the article template</li>',
    '<li>Fifteen pages built on WordPress from the approved design, including the article template</li>')
rep('<li>Your copy placed and formatted, with meta titles and descriptions</li>',
    '<li>Copy written by us, with meta titles and descriptions, for your approval</li>')
rep('<li>Two rounds of feedback on the working website</li>', '<li>One round of feedback on the working website</li>')
rep('>About 1.5 to 2 weeks of build time<', '>About 1 week of build time<')
rep('<li>Your copy placed on all 22 pages</li>', '<li>Copy written and placed on all fifteen pages</li>')
rep('Four stages, <span style="color:#6B4E91;">approximately 3 to 4 weeks</span>',
    'Four stages, <span style="color:#6B4E91;">approximately 2 to 3 weeks</span>')
rep('$1,625 on the $6,500 package', '$1,700 on the $6,800 phase one', 2)
rep('$2,275 on the $6,500 package', '$2,380 on the $6,800 phase one')
rep('$975 on the $6,500 package', '$1,020 on the $6,800 phase one')
# duplicate line left over from an earlier edit
rep('<li>Enquiry forms emailed to you and stored as a safeguard</li><li>Enquiry forms routed to the right person at Duco</li>',
    '<li>Enquiry forms emailed to the right person at Duco and stored as a safeguard</li>')

# ---- nothing gets lost: proportionate to a site with little traffic to protect
rep('Duco’s current website already has pages that Google indexes and partners link to: your solution pages, case studies and articles. Every address is reviewed with you: it moves to its new home with a permanent redirect, or, where a page may no longer be needed, we agree together whether to move it into the new design or retire it. It’s the least glamorous part of the project, and we put the most care into it.',
    'Your current site ranks for about 30 searches and brings in roughly 7 visits a month, so there is not much traffic at risk. What is worth protecting is the handful of addresses that Google does index and that partners link to. Every one is reviewed with you: it moves to its new home with a permanent redirect, or we agree to retire it. The bigger prize is on the other side of the move, in the Essential Eight hub and the service pages, where the searches your buyers actually run are going to people who are not Duco.')

# ---- terms
rep('Two rounds of feedback on the working site. Extra rounds are $370 (ex gst) each.',
    'One round of feedback on the working site, which is what the Growth package includes. Extra rounds are $370 (ex gst) each.')
rep('Approximately 3 to 4 weeks of build time, starting once the proposal is signed and final copy and images are approved. The timeline pauses while we wait on feedback or approvals.',
    'Approximately 2 to 3 weeks of build time, starting once the proposal is signed and your brand assets are approved. The timeline pauses while we wait on feedback or approvals. A December start means an indicative launch in late January, after the Christmas shutdown.')
rep('Duco supplies the copy and images. We place and format them, and flag anything that needs your attention. Technical claims (for example Essential Eight scope) are confirmed by your subject matter experts before launch.',
    'We write the copy from your material. Duco supplies brand assets and images, and your subject matter experts confirm technical claims (for example Essential Eight scope) before launch.')
rep('The case study partner price includes permission for Purple Giraffe to feature the Duco website as a case study, with Duco approving the case study content before it’s published.',
    'We would like to feature the new website as a Purple Giraffe case study after launch, with Duco approving anything we publish. It is not a condition of this price.')
PHASE_TILE = ('<div style="background:#FFFFFF;padding:26px;display:grid;gap:8px;align-content:start;transition:background .3s;" '
              'style-hover="background:#FFFFFF;"><b style="font-weight:600;">Phase two</b>'
              '<span style="font-size:14px;color:#5E5470;">The seven phase two pages are $370 each, $2,590 in total, and can be built after launch '
              'or out of your existing marketing hours. There is no obligation to proceed.</span></div>')
rep('<b style="font-weight:600;">Training and handover</b><span style="font-size:14px;color:#5E5470;">Recorded training videos for your team, and every login and account handed over at launch.</span></div>',
    '<b style="font-weight:600;">Training and handover</b><span style="font-size:14px;color:#5E5470;">Recorded training videos for your team, and every login and account handed over at launch.</span></div>' + PHASE_TILE)

# ---- disclaimer
rep('<li>All branding, images and video for the website, including logo files in vector format and your current icon set</li>',
    '<li>All branding, images and video for the website, including logo files in vector format and your current icon set</li><li>Your existing service material for us to write the copy from</li>')

# ---- investment: the package card becomes phase one, priced from the rate card
PKG_CARD_OLD = ('<span style="font-size:11px;padding:6px 12px;border-radius:999px;background:rgba(107,78,145,.14);color:#6B4E91;'
                'border:1px solid rgba(107,78,145,.3);">CASE STUDY PARTNER PRICE</span></div><div style="display:flex;flex-wrap:wrap;'
                'justify-content:space-between;align-items:end;gap:16px;"><div style="display:grid;gap:4px;">'
                '<span style="font-weight:600;font-size:22px;color:#2E1A47;">Authority website, template design</span>'
                '<span style="font-size:14px;color:#6E6380;">22 pages · WordPress · approximately 3 to 4 weeks of build time</span></div>'
                '<div style="display:grid;justify-items:end;gap:2px;"><span style="font-size:14px;color:#6E6380;">Regular price <s>$7,950</s></span>'
                '<span style="font-weight:300;font-size:clamp(40px,4.4vw,56px);line-height:.95;letter-spacing:-.03em;color:#2E1A47;">$6,500</span>'
                '<span style="font-size:13px;color:#6E6380;">one-off, ex gst</span></div></div>'
                '<p style="margin:0;font-size:14px;color:#5E5470;background:rgba(107,78,145,.06);border-radius:12px;padding:12px 16px;">'
                'We’d like to feature Duco’s new website as a Purple Giraffe case study, so we’re offering this build at $6,500 '
                'instead of $7,950. It includes the two pages above the Authority limit of 20 (Our clients and Airia).</p>')
PKG_CARD_NEW = ('<span style="font-size:11px;padding:6px 12px;border-radius:999px;background:rgba(107,78,145,.14);color:#6B4E91;'
                'border:1px solid rgba(107,78,145,.3);">PHASE ONE</span></div><div style="display:flex;flex-wrap:wrap;'
                'justify-content:space-between;align-items:end;gap:16px;"><div style="display:grid;gap:4px;">'
                '<span style="font-weight:600;font-size:22px;color:#2E1A47;">Growth website, template design</span>'
                '<span style="font-size:14px;color:#6E6380;">15 pages · WordPress · approximately 2 to 3 weeks of build time</span></div>'
                '<div style="display:grid;justify-items:end;gap:2px;"><span style="font-size:14px;color:#6E6380;">$4,950 package + $1,850 for five extra pages</span>'
                '<span style="font-weight:300;font-size:clamp(40px,4.4vw,56px);line-height:.95;letter-spacing:-.03em;color:#2E1A47;">$6,800</span>'
                '<span style="font-size:13px;color:#6E6380;">one-off, ex gst</span></div></div>'
                '<p style="margin:0;font-size:14px;color:#5E5470;background:rgba(107,78,145,.06);border-radius:12px;padding:12px 16px;">'
                'Our standard rates, with no discount: the Growth package covers ten pages, and the five pages above that are charged at '
                '$370 each, written and built. Phase two adds the remaining seven pages for $2,590 when you are ready. '
                'Everything below is optional, and the totals update as you choose.</p>')
rep(PKG_CARD_OLD, PKG_CARD_NEW)
rep('Build time · approximately 3 to 4 weeks, after sign-off', 'Build time · approximately 2 to 3 weeks, after sign-off')

# ---- data: pages carry a phase, and the extras carry the sprint and phase two
rx(r"\{ n: 'Home',", "{ phase: 1, n: 'Home',")
for name in ['Cyber security', 'Essential Eight', 'Endpoint Foundation', 'Cloud, Azure and M365', 'ServiceNow',
             'Data and AI', 'Managed IT services', 'ICT professional services', 'Resource augmentation',
             'About Duco', 'Contact', 'Insights', 'Article', 'Privacy policy']:
    rep("{ n: '%s'," % name, "{ phase: 1, n: '%s'," % name)
for name in ['Domain Separation', 'Airia', 'Strategic advisory', 'Industries', 'Testimonials', 'Our clients', 'Careers']:
    rep("{ n: '%s'," % name, "{ phase: 2, n: '%s'," % name)

rep("const pages = PAGES.map((pg, i) => ({ ...pg, num: String(i + 1).padStart(2, '0')",
    "const pagesAll = PAGES.slice().sort((a, b) => a.phase - b.phase);\n    const pages = pagesAll.map((pg, i) => ({ ...pg, num: String(i + 1).padStart(2, '0')")
rep('      pages, mapToday:', '      pages, pages1: pages.filter(p => p.phase === 1), pages2: pages.filter(p => p.phase === 2), mapToday:')

# The Growth package covers ten pages, so five of phase one's fifteen are extras, selected by default.
rep("sup: (props.includeGrowthSupport ?? false) ? 'growth-0' : 'none', addons: {},",
    "sup: (props.includeGrowthSupport ?? false) ? 'growth-0' : 'none', addons: { extraPage: 5 },")
rep("design: props.recommendedDesign ?? 'branded', pkg: 'authority', sprint: false, care: 'care', host: 'own',",
    "design: props.recommendedDesign ?? 'branded', pkg: 'growth', sprint: false, care: 'care', host: 'own',")
rep("const base = pk.id === 'authority' && s.design === 'branded' ? 6500 : pk.price[s.design];",
    "const base = pk.price[s.design];")
rep("a.id === 'ga4gtm' && s.pkg === 'authority'", "a.id === 'ga4gtm' && s.pkg === 'growth'")

rep("  { id: 'copyReview', name: 'Copy review for SEO, GEO and AEO (hours)', price: 185, qty: true },\n  { id: 'logoAnimation', name: 'Animated Duco logo (header and home page hero)', price: 1480, qty: false },",
    "  { id: 'sprint', name: 'Website strategy sprint, before we design', price: 1900, qty: false },\n"
    "  { id: 'extraPage', name: 'Extra page (written, designed and built)', price: 370, qty: true },\n"
    "  { id: 'phaseTwo', name: 'Phase two: the remaining seven pages', price: 2590, qty: false },\n"
    "  { id: 'logoAnimation', name: 'Animated Duco logo, built from your file', price: 370, qty: false },")
# extraPage has moved up the list, so drop the old entry
rep("  { id: 'extraPage', name: 'Extra page (written, designed and built)', price: 370, qty: true },\n  { id: 'extraPageCopy'",
    "  { id: 'extraPageCopy'")
# copyReview is dropped above: we write the copy, so there is nothing to review separately
rx(r"  copyReview: \{ unit: 'per hour', rec: true,.*?\},\n", "")

rx(r"  logoAnimation: \{ unit: 'one-off', rec: false, what: '[^']*', why: '[^']*' \},",
   "  sprint: { unit: 'one-off', rec: true, what: 'A 90-minute goals and audience workshop with your team, research into five competitors, an SEO and AI visibility audit of your current site, then a recommended sitemap, a content plan and the keywords and questions worth targeting on every page, written up and presented back to you.', why: 'The 22-page structure in this proposal came from one planning conversation. The sprint tests it against what your buyers actually search for before we build, and the research stage of your website package is waived if you proceed within 60 days, so part of it comes back.' },\n"
   "  phaseTwo: { unit: 'one-off', rec: false, what: 'The remaining seven pages written and built on your approved templates: Strategic advisory, Domain Separation, Airia, Industries, Testimonials, Our clients and Careers. Seven pages at $370 each.', why: 'Add it now if you would rather do the whole site in one go. Otherwise it waits until your client approvals are in place, and it can come out of your existing 20 hours a month instead.' },\n"
   "  logoAnimation: { unit: 'one-off', rec: false, what: 'Your animated Duco logo in the header and the home page hero graphic, built into the site so it stays fast and respects reduced-motion settings. About two hours at $185. This is the build only.', why: 'Jason asked for it, and it only works if the animation already exists as a Lottie, SVG or video file. If it has to be created, that is design work and our graphic designer quotes it separately.' },")
rx(r"  extraPage: \{ unit: 'per page', rec: false, what: '[^']*', why: '[^']*' \},",
   "  extraPage: { unit: 'per page', rec: false, what: 'A page beyond the ten in the Growth package, written and built by us on one of your approved page templates. Five of these make up phase one\\u2019s fifteen pages.', why: 'Add more if the structure grows, for example an SMB1001 page or a page for each ServiceNow module.' },")
rx(r"  extraPageCopy: \{ unit: 'per page', rec: false, what: '[^']*', why: '[^']*' \},",
   "  extraPageCopy: { unit: 'per page', rec: false, what: 'A page beyond the ten in the Growth package, using copy your team supplies, built on one of your approved page templates.', why: 'Cheaper than a written page, for anything your team has already documented.' },")
rx(r"  extraReview: \{ unit: 'per round', rec: false, what: '[^']*', why: '[^']*' \},",
   "  extraReview: { unit: 'per round', rec: false, what: 'One more round of feedback and changes, on top of the round on the working site included in the Growth package.', why: 'Useful if several people at Duco need to sign off, for example technical reviewers for the Essential Eight and Endpoint Foundation pages.' },")

# ---- ongoing support: name the development track as well
rep('<span style="font-size:13px;color:#6E6380;">One-off changes instead: $185 per hour ex GST (1 hour minimum), or $930 ex GST for a 5-hour block used within 3 months.</span>',
    '<span style="font-size:13px;color:#6E6380;">If you would rather have build hours than content hours, our website development retainer is $929 a month for 5 hours or $1,759 for 10 (ex GST). One-off changes instead: $185 per hour ex GST (1 hour minimum), or $930 ex GST for a 5-hour block used within 3 months.</span>')

# ---- hosting: offer the handover route a security team is likelier to accept
rep('We build on your existing hosting provider. You keep paying them directly, and we need access to the account.',
    'We build on your existing hosting provider. You keep paying them directly. Either you give us access, or we build on our staging and hand your team a deployable package to put live themselves.')

# ---- PDF payload
rep("const sel = { pkg: { name: 'Authority website, template design', regular: 7950, price: c.base }",
    "const sel = { pkg: { name: 'Growth website, template design, phase one', regular: c.base, price: c.base }")


# ---- the sitemap grid becomes two grids, one per phase
GRID_RX = (r'(<div style="display:grid;grid-template-columns:repeat\(auto-fill,minmax\(min\(100%,280px\),1fr\)\);gap:12px;'
           r'animation:fadeUp \.5s cubic-bezier\(\.2,\.7,\.2,1\) both;">)\s*<sc-for list="\{\{ pages \}\}" as="pg" '
           r'hint-placeholder-count="8">(.*?)</sc-for>\s*</div>')
m = re.search(GRID_RX, t, re.S)
if not m:
    problems.append('REGEX x0 (want 1): sitemap pages grid')
else:
    grid_open, card = m.group(1), m.group(2)
    def band(eyebrow, note):
        return ('<div data-reveal="" style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;'
                'gap:8px 20px;margin:28px 0 14px;"><span style="font-size:12px;letter-spacing:.12em;color:#6B4E91;">' + eyebrow +
                '</span><span style="font-size:14px;color:#5E5470;">' + note + '</span></div>')
    blocks = (
        band('PHASE ONE · LIVE AT LAUNCH', 'Fifteen pages, written and built by us, in the $6,800 phase one price') +
        grid_open + '<sc-for list="{{ pages1 }}" as="pg" hint-placeholder-count="15">' + card + '</sc-for></div>' +
        band('PHASE TWO · WHEN YOU’RE READY', 'Seven pages at $370 each, $2,590 in total, or out of your marketing hours') +
        grid_open + '<sc-for list="{{ pages2 }}" as="pg" hint-placeholder-count="7">' + card + '</sc-for></div>'
    )
    t = t[:m.start()] + blocks + t[m.end():]
    print('sitemap split into two phases')


# ============================================================================
# 24. Kelly, 2 December: do not name the package, the price is already agreed
#     at $6,500, and let the scope do the talking. Everything the structure
#     calls for is included at that fee, delivered in two waves because seven
#     pages wait on approvals Duco does not have yet. The value is stated once,
#     quietly, and never as a discount.
# ============================================================================
FEE = 6500

# ---- no package names anywhere a reader can reach, including the page source
rx(r"const PKGS = \[.*?\n\];",
   "const PKGS = [\n"
   "  { id: 'growth', name: 'Your new website', sub: '22 pages', best: 'Duco', pages: '22 pages', platform: 'WordPress',\n"
   "    research: 'Goals, audience, competitors, SEO and AI visibility, then keywords and copy for every page',\n"
   "    bd: 'Our website framework styled to your brand', cd: 'Bespoke design system and templates for every page type',\n"
   "    review: '2 rounds on the working site', time: { branded: '3 to 4 weeks', custom: '5 weeks' },\n"
   "    price: { branded: " + str(FEE) + ", custom: " + str(FEE) + " } }\n];")
rx(r"\n      recDesign: recD === 'custom' \? 'Custom' : 'Branded', recPrice: [^\n]*", "")
rep("const base = pk.price[s.design];", "const base = " + str(FEE) + ";")
rep("sup: (props.includeGrowthSupport ?? false) ? 'growth-0' : 'none', addons: { extraPage: 5 },",
    "sup: (props.includeGrowthSupport ?? false) ? 'growth-0' : 'none', addons: {},")
rep("pkgLine: c.pk.name + ', ' + (s.design === 'branded' ? 'template' : 'custom'),", "pkgLine: 'Your new website',")

# ---- cover
rep('Fifteen pages on WordPress at launch, organised around what Duco helps with and how Duco works with clients, with dedicated pages for Essential Eight and Endpoint Foundation. We write the copy. Seven more pages follow in phase two, when the client approvals they depend on are in place. Launch in approximately 2 to 3 weeks of build time, once the proposal is signed and your brand assets are approved.',
    'Twenty-two pages on WordPress, organised around what Duco helps with and how Duco works with clients, with dedicated pages for Essential Eight, Endpoint Foundation and ServiceNow Domain Separation. We write the copy. The first fifteen pages go live in approximately 3 to 4 weeks of build time once the proposal is signed, and the rest follow as soon as the client approvals they depend on are in place.')

# ---- objective
rep('Dedicated pages for Essential Eight and Endpoint Foundation from launch, so buyers see depth, not a list of services. Domain Separation and Airia follow in phase two.',
    'Dedicated pages for Essential Eight and Endpoint Foundation from launch, so buyers see depth, not a list of services, with Domain Separation and Airia in the second wave.')
rep('An FAQ and testimonial highlights on the home page from launch, then the Testimonials and Our clients pages in phase two, once each client has approved being named.',
    'An FAQ and testimonial highlights on the home page from launch, then the Testimonials and Our clients pages in the second wave, once each client has approved being named.')

# ---- recommendation
rep('Growth website, <span style="color:#6B4E91;">template design, in two phases</span>',
    'Your new website, <span style="color:#6B4E91;">built in two waves</span>')
rep('letter-spacing:-.02em;line-height:1;">Growth</span>', 'letter-spacing:-.02em;line-height:1;">The full build</span>')
rep('15 pages at launch · WordPress · template design', '22 pages · WordPress · styled to the Duco brand')
rep('<span>Approximately 2 to 3 weeks of build time, once the proposal is signed and your brand assets are approved</span>',
    '<span>Approximately 3 to 4 weeks of build time to the first wave, once the proposal is signed and your brand assets are approved</span>')
rep('>Fifteen pages now, seven when you’re ready</b>', '>The whole structure, live in two waves</b>')
rep('The structure we agreed comes to 22 pages. Fifteen can go live now. The other seven wait on approvals that are not in place yet, including the client names for Testimonials and Our clients. Splitting the build puts the pages that win work live first, and keeps phase one inside your budget at our standard rates, with no discount to unwind later.',
    'All 22 pages are in. Fifteen go live at launch, and seven wait on approvals that are not in place yet, including the client names behind Testimonials and Our clients. Building in two waves means the pages that win work are live while those approvals are still moving, rather than the whole site waiting on them.')
rep('>Template design, because the Duco brand is already defined</b>', '>Your brand, not a redesign of it</b>')
rep('We style our framework to Duco’s logo, colours, icons and guidelines. It is faster than a bespoke design, and it keeps the budget on the pages that win work.',
    'We style our website framework to Duco’s logo, colours, icons and brand guidelines, with the white-led look Jason asked for and your blues marking each section. It is faster than designing from scratch, and it keeps the work on the pages that win business.')
rep('Care covers plugin, theme and security updates, backups and a monthly report. For a cyber security business, an unpatched website is not an option. After launch, phase two and the Essential Eight articles (Intune, Maturity Level 2, Autopilot and LAPS) can come out of your existing 20 hours a month.',
    'Care covers plugin, theme and security updates, backups and a monthly report. For a cyber security business, an unpatched website is not an option. After launch, the Essential Eight articles (Intune, Maturity Level 2, Autopilot and LAPS) can come out of your existing 20 hours a month.')

# ---- sitemap
rep('Fifteen pages now, <span style="color:#6B4E91;">seven when you’re ready</span>',
    'Twenty-two pages, <span style="color:#6B4E91;">live in two waves</span>')
rep('The structure is the one we agreed with you: Solutions split into What we help with and How we work with you, then Industries, Testimonials, Insights, About Duco, Careers and Contact. Phase one builds the pages that carry a sales conversation and have search demand behind them. Phase two adds the rest at $370 a page, when you are ready.',
    'The structure is the one we agreed with you: Solutions split into What we help with and How we work with you, then Industries, Testimonials, Insights, About Duco, Careers and Contact. Every page here is included. The first wave carries the pages with search demand and sales value behind them, and the second follows as your approvals land.')
rep('PHASE ONE · LIVE AT LAUNCH', 'WAVE ONE · LIVE AT LAUNCH')
rep('Fifteen pages, written and built by us, in the $6,800 phase one price', 'Fifteen pages, written and built by us')
rep('PHASE TWO · WHEN YOU’RE READY', 'WAVE TWO · AS YOUR APPROVALS LAND')
rep('Seven pages at $370 each, $2,590 in total, or out of your marketing hours', 'Seven pages, included, built once the names and detail are confirmed')

# ---- process
rep('Four stages, <span style="color:#6B4E91;">approximately 2 to 3 weeks</span>',
    'Four stages, <span style="color:#6B4E91;">approximately 3 to 4 weeks</span>')
rep('>About 1 week of build time<', '>About 1.5 to 2 weeks of build time<', 2)
rep('<li>One round of feedback on the working website</li>', '<li>Two rounds of feedback on the working website</li>')
rep('<li>Recorded training videos and 30 days of fixes</li>',
    '<li>Recorded training videos and 30 days of fixes</li><li>Wave two pages written and published as your approvals land</li>')
rep('<li>Copy written and placed on all fifteen pages</li>', '<li>Copy written and placed on all twenty-two pages</li>')
rep('$1,700 on the $6,800 phase one', '$1,625 of the agreed fee', 2)
rep('$2,380 on the $6,800 phase one', '$2,275 of the agreed fee')
rep('$1,020 on the $6,800 phase one', '$975 of the agreed fee')

# ---- terms
rep('One round of feedback on the working site, which is what the Growth package includes. Extra rounds are $370 (ex gst) each.',
    'Two rounds of feedback on the working site. Extra rounds are $370 (ex gst) each.')
rep('Approximately 2 to 3 weeks of build time, starting once the proposal is signed and your brand assets are approved.',
    'Approximately 3 to 4 weeks of build time to the first wave, starting once the proposal is signed and your brand assets are approved.')
rep('<b style="font-weight:600;">Phase two</b><span style="font-size:14px;color:#5E5470;">The seven phase two pages are $370 each, $2,590 in total, and can be built after launch or out of your existing marketing hours. There is no obligation to proceed.</span>',
    '<b style="font-weight:600;">The second wave</b><span style="font-size:14px;color:#5E5470;">The seven second-wave pages are included in the fee. We write and publish them once the approvals they depend on are in place, and there is no separate charge or new quote.</span>')

# ---- investment card: the agreed fee, and the inclusions stated once, quietly
CARD_OLD_2 = ('border:1px solid rgba(107,78,145,.3);">PHASE ONE</span></div><div style="display:flex;flex-wrap:wrap;'
              'justify-content:space-between;align-items:end;gap:16px;"><div style="display:grid;gap:4px;">'
              '<span style="font-weight:600;font-size:22px;color:#2E1A47;">Growth website, template design</span>'
              '<span style="font-size:14px;color:#6E6380;">15 pages · WordPress · approximately 2 to 3 weeks of build time</span></div>'
              '<div style="display:grid;justify-items:end;gap:2px;"><span style="font-size:14px;color:#6E6380;">$4,950 package + $1,850 for five extra pages</span>'
              '<span style="font-weight:300;font-size:clamp(40px,4.4vw,56px);line-height:.95;letter-spacing:-.03em;color:#2E1A47;">$6,800</span>'
              '<span style="font-size:13px;color:#6E6380;">one-off, ex gst</span></div></div>'
              '<p style="margin:0;font-size:14px;color:#5E5470;background:rgba(107,78,145,.06);border-radius:12px;padding:12px 16px;">'
              'Our standard rates, with no discount: the Growth package covers ten pages, and the five pages above that are charged at '
              '$370 each, written and built. Phase two adds the remaining seven pages for $2,590 when you are ready. '
              'Everything below is optional, and the totals update as you choose.</p>')
CARD_NEW_2 = ('border:1px solid rgba(107,78,145,.3);">AS AGREED</span></div><div style="display:flex;flex-wrap:wrap;'
              'justify-content:space-between;align-items:end;gap:16px;"><div style="display:grid;gap:4px;">'
              '<span style="font-weight:600;font-size:22px;color:#2E1A47;">Your new website</span>'
              '<span style="font-size:14px;color:#6E6380;">22 pages · WordPress · approximately 3 to 4 weeks of build time to the first wave</span></div>'
              '<div style="display:grid;justify-items:end;gap:2px;"><span style="font-size:14px;color:#6E6380;">Fixed fee</span>'
              '<span style="font-weight:300;font-size:clamp(40px,4.4vw,56px);line-height:.95;letter-spacing:-.03em;color:#2E1A47;">$6,500</span>'
              '<span style="font-size:13px;color:#6E6380;">one-off, ex gst</span></div></div>'
              '<p style="margin:0;font-size:14px;color:#5E5470;background:rgba(107,78,145,.06);border-radius:12px;padding:12px 16px;">'
              'All 22 pages, written and built, with everything we put into our most comprehensive website work: research and keywords '
              'for every page, two rounds on the working site, schema, tracking, training and 30 days of fixes. At the figure we agreed '
              'with you. Everything below it is optional, and the totals update as you choose.</p>')
rep(CARD_OLD_2, CARD_NEW_2)
rep('Build time · approximately 2 to 3 weeks, after sign-off', 'Build time · approximately 3 to 4 weeks to the first wave')

# ---- extras: the second wave is included, so it is not for sale
rx(r"  \{ id: 'phaseTwo', name: 'Phase two: the remaining seven pages', price: 2590, qty: false \},\n", "")
rx(r"  phaseTwo: \{ unit: 'one-off', rec: false, what: '[^']*', why: '[^']*' \},\n", "")
rx(r"  extraPage: \{ unit: 'per page', rec: false, what: '[^']*', why: '[^']*' \},",
   "  extraPage: { unit: 'per page', rec: false, what: 'A page beyond the 22 in this proposal, written and built by us on one of your approved page templates.', why: 'If the structure grows, for example an SMB1001 page or a page for each ServiceNow module.' },")
rx(r"  extraPageCopy: \{ unit: 'per page', rec: false, what: '[^']*', why: '[^']*' \},",
   "  extraPageCopy: { unit: 'per page', rec: false, what: 'A page beyond the 22 in this proposal, using copy your team supplies, built on one of your approved page templates.', why: 'Cheaper than a written page, for anything your team has already documented.' },")
rx(r"  extraReview: \{ unit: 'per round', rec: false, what: '[^']*', why: '[^']*' \},",
   "  extraReview: { unit: 'per round', rec: false, what: 'One more round of feedback and changes, on top of the two rounds on the working site already included.', why: 'Useful if several people at Duco need to sign off, for example technical reviewers for the Essential Eight and Endpoint Foundation pages.' },")
rx(r"  sprint: \{ unit: 'one-off', rec: true, what: '([^']*)', why: '[^']*' \},",
   "  sprint: { unit: 'one-off', rec: false, what: 'A 90-minute goals and audience workshop with your team, research into five competitors, an SEO and AI visibility audit of your current site, then a recommended sitemap, a content plan and the keywords and questions worth targeting on every page, written up and presented back to you.', why: 'The structure in this proposal came from one planning conversation. The sprint tests it against what your buyers actually search for before we build. The research already included in your build is waived if you add it, so you are not paying twice.' },")

# ---- PDF payload
rep("const sel = { pkg: { name: 'Growth website, template design, phase one', regular: c.base, price: c.base }",
    "const sel = { pkg: { name: 'Your new website', regular: c.base, price: c.base }")


# ---- last traces of our internal package naming, which a reader can see in the page source
rep("{ k: 'growth-' + i, name: 'Growth ' + o[0] + 'h', price: fmt(o[1]) }", "{ k: 'growth-' + i, name: o[0] + ' hours', price: fmt(o[1]) }")
rx(r"\n  \{ id: 'shopifyCare', name: 'Shopify Care', m: 199, shop: true \}", "")
rep("const CARE = [\n  { id: 'hosting', name: 'Hosting', m: 89, shop: false },\n  { id: 'care', name: 'Care', m: 229, shop: false },\n  { id: 'carePlus', name: 'Care Plus', m: 499, shop: false },\n];",
    "const CARE = [\n  { id: 'hosting', name: 'Hosting', m: 89, shop: false },\n  { id: 'care', name: 'Care', m: 229, shop: false },\n  { id: 'carePlus', name: 'Care Plus', m: 499, shop: false }\n];")
for aid in ['extraProducts', 'ecomTracking', 'customShopify']:
    rx(r"\n  \{ id: '%s',[^\n]*" % aid, "")
    rx(r"\n  %s: \{ unit: '[^']*', rec: false, what: '[^']*', why: '[^']*' \}," % aid, "")


# ============================================================================
# 25. Duco's own logo animation, supplied by Jason as a Lottie file, runs in the
#     cover lockup and the contents rail. Recoloured to Duco navy for the white
#     page; the original white version is kept for dark backgrounds. The player
#     and the animation are served from /proposals/DUCO/, not a CDN.
# ============================================================================
rep(WORDMARK, '<img src="/proposals/DUCO/duco-logo.svg" alt="Duco" width="350" height="125" '
              'style="display:block;height:44px;width:auto;">')
rep(RAILMARK, '<img src="/proposals/DUCO/duco-logo.svg" alt="Duco" width="350" height="125" '
              'style="display:block;height:55px;width:auto;">')

# The animation is Duco's own file, so building it in is part of the work, not an extra.
rx(r"\n  \{ id: 'logoAnimation', name: 'Animated Duco logo, built from your file', price: 370, qty: false \},", "")
rx(r"\n  logoAnimation: \{ unit: 'one-off', rec: false, what: '[^']*', why: '[^']*' \},", "")
rep('Light and white-led, with Duco’s blue and grey in the hero, your current icons and your brand guidelines throughout, plus an animated Duco logo as an option.',
    'Light and white-led, with Duco’s blue and grey in the hero, your current icons and your brand guidelines throughout, and your animated logo, the one at the top of this page, in the header and the home page hero.')
rep('<li>Light and white-led, with Duco’s blue and grey in the top fold and lighter blues marking each section</li>',
    '<li>Light and white-led, with Duco’s blue and grey in the top fold and lighter blues marking each section</li>'
    '<li>Your logo animation in the header and the home page hero graphic, built to stay fast and to respect reduced-motion settings</li>')
rep('<b style="font-weight:600;">From Duco:</b> Access details, brand assets (logo files, icons, and the logo animation file if you have one), your existing material for us to write from, and one contact for feedback.',
    '<b style="font-weight:600;">From Duco:</b> Access details, brand assets (logo files and your icon set; we already have your logo animation), your existing material for us to write from, and one contact for feedback.')
rep('<li>The logo animation file, if one exists, for the animated header and home page graphic</li>', '')


# ---- the Purple Giraffe logo was small next to Duco's wordmark in the cover lockup
rep('<img src="f16ea72b-3fe3-4bb0-9575-03b73ebf3770" alt="Purple Giraffe" style="height:52px;width:auto;display:block;">',
    '<img src="f16ea72b-3fe3-4bb0-9575-03b73ebf3770" alt="Purple Giraffe" style="height:72px;width:auto;display:block;">')
rep('<img src="/proposals/DUCO/duco-logo.svg" alt="Duco" width="350" height="125" style="display:block;height:44px;width:auto;">',
    '<img src="/proposals/DUCO/duco-logo.svg" alt="Duco" width="350" height="125" style="display:block;height:50px;width:auto;">')

# ---- the recommendation card: hold the left pane while the reasons scroll past it.
# overflow:hidden on an ancestor stops position:sticky working, so both wrappers use
# overflow:clip, which still clips to the rounded corners.
rep('<div data-reveal="" style="position:relative;border-radius:32px;border:2px solid #2E1A47;overflow:hidden;box-shadow:0 60px 140px -50px rgba(107,78,145,.55);">\n      <div style="position:relative;border-radius:31px;background:#FFFFFF;display:flex;flex-wrap:wrap;overflow:hidden;">\n        <div style="flex:1 1 380px;padding:clamp(28px,4vw,48px);display:grid;gap:24px;align-content:start;background:#FFFFFF;">',
    '<div data-reveal="" style="position:relative;border-radius:32px;border:2px solid #2E1A47;overflow:clip;box-shadow:0 60px 140px -50px rgba(107,78,145,.55);">\n      <div style="position:relative;border-radius:31px;background:#FFFFFF;display:flex;flex-wrap:wrap;overflow:clip;">\n        <div data-sticky-col="" style="flex:1 1 380px;padding:clamp(28px,4vw,48px);display:grid;gap:24px;align-content:start;background:#FFFFFF;">')
STICKY_CSS = """[data-sticky-col]{align-self:flex-start}
@media (min-width:900px){[data-sticky-col]{position:sticky;top:24px}}
"""
rep('[data-pagecard]{position:relative;cursor:default}', STICKY_CSS + '[data-pagecard]{position:relative;cursor:default}')


# ============================================================================
# 26. Drop the two-wave framing. It was there to fit a budget, and the budget
#     question is settled: one build, 22 pages, one fee. The dependency it was
#     protecting (pages that need Duco's sign-off before they can go live) is
#     now a single line in the sitemap and one tile in the terms.
# ============================================================================

# ---- cover
rep('Twenty-two pages on WordPress, organised around what Duco helps with and how Duco works with clients, with dedicated pages for Essential Eight, Endpoint Foundation and ServiceNow Domain Separation. We write the copy. The first fifteen pages go live in approximately 3 to 4 weeks of build time once the proposal is signed, and the rest follow as soon as the client approvals they depend on are in place.',
    'Twenty-two pages on WordPress, organised around what Duco helps with and how Duco works with clients, with dedicated pages for Essential Eight, Endpoint Foundation and ServiceNow Domain Separation. We write the copy. Launch in approximately 3 to 4 weeks of build time, once the proposal is signed and your brand assets are approved.')

# ---- objective
rep('Dedicated pages for Essential Eight and Endpoint Foundation from launch, so buyers see depth, not a list of services, with Domain Separation and Airia in the second wave.',
    'Dedicated pages for Essential Eight, Endpoint Foundation, ServiceNow Domain Separation and Airia, so buyers see depth, not a list of services.')
rep('An FAQ and testimonial highlights on the home page from launch, then the Testimonials and Our clients pages in the second wave, once each client has approved being named.',
    'Client logos, partner logos, testimonials and case studies, named once each client has approved it, plus an FAQ on the home page.')

# ---- recommendation
rep('Your new website, <span style="color:#6B4E91;">built in two waves</span>',
    'Your new website, <span style="color:#6B4E91;">all twenty-two pages</span>')
rep('<span>Approximately 3 to 4 weeks of build time to the first wave, once the proposal is signed and your brand assets are approved</span>',
    '<span>Approximately 3 to 4 weeks of build time, once the proposal is signed and your brand assets are approved</span>')
rep('>The whole structure, live in two waves</b>', '>The whole structure, nothing left out</b>')
rep('All 22 pages are in. Fifteen go live at launch, and seven wait on approvals that are not in place yet, including the client names behind Testimonials and Our clients. Building in two waves means the pages that win work are live while those approvals are still moving, rather than the whole site waiting on them.',
    'Every page in the structure we agreed is in this build: the eight solution areas, the specialist pages for Essential Eight, Endpoint Foundation, Domain Separation and Airia, Industries, Testimonials, Our clients, Insights with its article template, About Duco, Careers, Contact and the privacy policy. Twenty-two in all, written and built, with the research and keywords behind each one.')

# ---- sitemap heading and intro
rep('Twenty-two pages, <span style="color:#6B4E91;">live in two waves</span>',
    'Twenty-two pages, <span style="color:#6B4E91;">one clear structure</span>')
rep('The structure is the one we agreed with you: Solutions split into What we help with and How we work with you, then Industries, Testimonials, Insights, About Duco, Careers and Contact. Every page here is included. The first wave carries the pages with search demand and sales value behind them, and the second follows as your approvals land.',
    'The structure is the one we agreed with you: Solutions split into What we help with and How we work with you, then Industries, Testimonials, Insights, About Duco, Careers and Contact. Every page here is written and built as part of the fee. A few of them need your sign-off before they can go live, and we flag those as we go.')

# ---- process
rep('<li>Recorded training videos and 30 days of fixes</li><li>Wave two pages written and published as your approvals land</li>',
    '<li>Recorded training videos and 30 days of fixes</li>')

# ---- terms
rep('<b style="font-weight:600;">The second wave</b><span style="font-size:14px;color:#5E5470;">The seven second-wave pages are included in the fee. We write and publish them once the approvals they depend on are in place, and there is no separate charge or new quote.</span>',
    '<b style="font-weight:600;">Pages that need your sign-off</b><span style="font-size:14px;color:#5E5470;">A few pages wait on decisions only Duco can make: the client names on Testimonials and Our clients, and the industries list. They are written and built either way. If a decision is still open at launch we publish that page as soon as it lands, at no extra cost.</span>')

# ---- investment
rep('<span style="font-size:14px;color:#6E6380;">22 pages · WordPress · approximately 3 to 4 weeks of build time to the first wave</span>',
    '<span style="font-size:14px;color:#6E6380;">22 pages · WordPress · approximately 3 to 4 weeks of build time</span>')
rep('Build time · approximately 3 to 4 weeks to the first wave', 'Build time · approximately 3 to 4 weeks, after sign-off')
rep('All 22 pages, written and built, with everything we put into our most comprehensive website work: research and keywords for every page, two rounds on the working site, schema, tracking, training and 30 days of fixes. At the figure we agreed with you.',
    'All 22 pages, written and built, with everything we put into our most comprehensive website work: research and keywords for every page, two rounds on the working site, schema, tracking, training and 30 days of fixes. At the figure we agreed with you.')
rep('Approximately 3 to 4 weeks of build time to the first wave, starting once the proposal is signed and your brand assets are approved.',
    'Approximately 3 to 4 weeks of build time, starting once the proposal is signed and your brand assets are approved.')

# ---- one grid again, instead of two labelled phase bands
BAND_RX = (r'<div data-reveal="" style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;'
           r'gap:8px 20px;margin:28px 0 14px;"><span[^>]*>WAVE ONE.*?<sc-for list="\{\{ pages1 \}\}" as="pg" hint-placeholder-count="15">'
           r'(.*?)</sc-for></div>.*?<sc-for list="\{\{ pages2 \}\}" as="pg" hint-placeholder-count="7">.*?</sc-for></div>')
m = re.search(BAND_RX, t, re.S)
if not m:
    problems.append('REGEX x0 (want 1): sitemap phase bands')
else:
    card = m.group(1)
    grid = ('<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,280px),1fr));gap:12px;'
            'animation:fadeUp .5s cubic-bezier(.2,.7,.2,1) both;">'
            '<sc-for list="{{ pages }}" as="pg" hint-placeholder-count="22">' + card + '</sc-for></div>')
    t = t[:m.start()] + grid + t[m.end():]
    print('sitemap back to a single grid')

# two page counts left over from the phased version
rep('We write the copy for all fifteen pages,', 'We write the copy for all 22 pages,')
rep('<li>Fifteen pages built on WordPress from the approved design, including the article template</li>',
    '<li>Twenty-two pages built on WordPress from the approved design, including the article template</li>')


# ---- Alice's photo, supplied 2 December, replaces the initials placeholder on her team card
import base64 as _b64
_alice = _b64.b64encode(open('public/proposals/DUCO/pdf/alice.jpg', 'rb').read()).decode('ascii')
rep('<span aria-hidden="true" style="width:110px;height:130px;border-radius:16px;flex:none;border:1px solid rgba(46,26,71,.08);'
    'background:#F3F0F7;color:#6B4E91;font-weight:600;font-size:34px;display:grid;place-items:center;">AF</span>',
    '<img src="data:image/jpeg;base64,' + _alice + '" alt="Alice Fulton-Sherriff" width="110" height="130" '
    'style="width:110px;height:130px;border-radius:16px;flex:none;object-fit:cover;border:1px solid rgba(46,26,71,.08);display:block;">')


# ============================================================================
# 27. Kelly's feedback, 2 December.
# ============================================================================

# 1. Her wording for the second reason in the recommendation card
rep('>We write the copy, so the timeline is ours</b>', '>We write the copy, to reflect your business objectives</b>')
rep('Twenty-two pages of Essential Eight, Domain Separation and FinOps copy is a large writing job, and your engineers are busy. We write it from your current site, the material we have already developed with you, and a keyword plan for each page. Your subject matter experts review the technical pages before launch.',
    'Twenty-two pages of Essential Eight, Domain Separation and FinOps copy is a large writing job, and your engineers are busy. We write it from your current site, the material we have already developed with you to reflect your business needs, and a keyword plan for each page. Your subject matter experts review the technical pages before launch.')

# 3. Make it plain where responsibility sits if Duco keeps hosting and declines a care plan
rep('Happy with your current hosting provider? Keep it, and we build on it with access from you. Or we can host the website for you.',
    'Happy with your current hosting provider? Keep it, and we build on it with access from you. Or we can host the website for you. If you keep your own, the hosting environment stays with you and your provider.')
rep("Keeps your new website updated, secure and backed up after launch, on your hosting or ours. Month-to-month with 30 days' notice.",
    "Keeps your new website updated, secure and backed up after launch, on your hosting or ours. Month-to-month with 30 days' notice. Without a care plan, updates, backups and security sit with your team.")
AFTER_TILE = ('<div style="background:#FFFFFF;padding:26px;display:grid;gap:8px;align-content:start;transition:background .3s;" '
              'style-hover="background:#FFFFFF;"><b style="font-weight:600;">Looking after it after launch</b>'
              '<span style="font-size:14px;color:#5E5470;">We fix defects free for 30 days after launch. After that, if you look after hosting, '
              'updates and backups yourself, Purple Giraffe is not responsible for problems that come from the hosting environment or from updates '
              'we have not made. We are always happy to help, quoted at our hourly rate or out of your marketing hours.</span></div>')
rep('<b style="font-weight:600;">Warranty</b><span style="font-size:14px;color:#5E5470;">30 days of fixes after launch.</span></div>',
    '<b style="font-weight:600;">Warranty</b><span style="font-size:14px;color:#5E5470;">30 days of fixes after launch.</span></div>' + AFTER_TILE)

# 4. Kelly reads the case study as part of the deal, so say so, and keep Duco's approval right
rep('We would like to feature the new website as a Purple Giraffe case study after launch, with Duco approving anything we publish. It is not a condition of this price.',
    'We would like to feature the new website as a Purple Giraffe case study once it launches, and we have built that into this price. You approve the wording and the images before anything is published.')


# 2. Kelly asked for named clients. The two anonymous lines are not written anywhere on
#    purplegiraffe.com.au (they appear to be spoken in the video reel), so they are replaced with
#    named written testimonials taken verbatim from purplegiraffe.com.au/testimonial/, chosen
#    because they speak to a B2B buyer like Duco.
rep('"I would thoroughly recommend Purple Giraffe. Their staff is experienced and they understand our brand."</blockquote>'
    '<figcaption style="font-size:11px;color:#6B4E91;">PG CLIENT</figcaption>',
    '"Since working with Purple Giraffe, our brand awareness has been raised with more people knowing who we are and what we are '
    'capable of. Purple Giraffe are responsive, they are professional, and they deliver."</blockquote>'
    '<figcaption style="font-size:11px;color:#6B4E91;">MICHAEL JONES · CLARKE ENERGY</figcaption>')
rep('"The return on investment that you will get with them is absolutely brilliant."</blockquote>'
    '<figcaption style="font-size:11px;color:#6B4E91;">PG CLIENT</figcaption>',
    '"They are the complete outsourced marketing department without the payroll costs. Their unbiased advice, strategic thinking '
    'and organisational support are invaluable."</blockquote>'
    '<figcaption style="font-size:11px;color:#6B4E91;">ANTOINETTE BROPHY · DIRECTOR, O’NEILLS INTERNATIONAL SPORTS AUSTRALIA</figcaption>')
# the quotes are long, so ease the display size a little on these cards
rep('<blockquote style="margin:0;font-weight:300;font-size:28px;line-height:1.2;">', '<blockquote style="margin:0;font-weight:300;font-size:23px;line-height:1.25;">', 3)


# ============================================================================
# 28. Lynda and Alice, 3 December. Less is more, nothing that reads as AI, and
#     nothing that claims Duco has agreed to something they have not.
# ============================================================================

# ---- cover: a plain title, Alice's line, and nothing else before the thank you
rep('A website that shows what <span style="color:#6B4E91;">Duco’s engineers know.</span>',
    'A proposal for <span style="color:#6B4E91;">Duco’s new website.</span>')
rep('A new website for Duco, planned by marketers and built by our in-house team, so IT leaders can find Duco’s specialist expertise on Google and in AI search.',
    'Easier to find. Easier to navigate. A new website that helps prospective clients discover Duco in search and quickly get to the services they need.')
rx(r'<p style="margin:0;font-size:clamp\(15px,1\.15vw,17px\);color:#5E5470;">Twenty-two pages on WordPress.*?</p>', '')

# ---- thank you
rep('The following pages set out how we’ll build it and our interpretation of our discussions about what Duco needs. We have provided some options for your consideration.',
    'The following pages outline our approach to building Duco’s new website and how it addresses the priorities we discussed.')
rep('As your outsourced marketing team, we already know Duco well, from your marketing action plan through to your Essential Eight, Endpoint Foundation and ServiceNow content, and this website brings that work together in one place.',
    'As your outsourced marketing team, we already know Duco well, your services and the clients you want to reach. Building your new website is a natural extension of the work we already do together.')

# ---- objectives
rep('Dedicated pages for Essential Eight, Endpoint Foundation, ServiceNow Domain Separation and Airia, so buyers see depth, not a list of services.',
    'Dedicated pages for specialist services, giving buyers the detail they’re looking for and giving search engines more to find.')
rep('<span>Set up to support your LinkedIn, email, events and webinars</span>', '<span>Set up to support your LinkedIn, email and events</span>')

# ---- "brand assets are approved" goes, everywhere
rep('<span>Approximately 3 to 4 weeks of build time, once the proposal is signed and your brand assets are approved</span>',
    '<span>Approximately 3 to 4 weeks of build time, once the proposal is signed</span>')
rep('Approximately 3 to 4 weeks of build time, starting once the proposal is signed and your brand assets are approved.',
    'Approximately 3 to 4 weeks of build time, starting once the proposal is signed.')
rep('Timing starts once we have signed agreement to proceed, final approved copy and images.',
    'Timing starts once we have signed agreement to proceed.')

# ---- the four reasons: headline plus one short line
rep('>The whole structure, nothing left out</b>', '>Every page, in one build</b>')
rep('Every page in the structure we agreed is in this build: the eight solution areas, the specialist pages for Essential Eight, Endpoint Foundation, Domain Separation and Airia, Industries, Testimonials, Our clients, Insights with its article template, About Duco, Careers, Contact and the privacy policy. Twenty-two in all, written and built, with the research and keywords behind each one.',
    'Twenty-two pages, written and built, with the research and keywords behind each one.')
rep('We style our website framework to Duco’s logo, colours, icons and brand guidelines, with the white-led look Jason asked for and your blues marking each section. It is faster than designing from scratch, and it keeps the work on the pages that win business.',
    'We style our framework to Duco’s logo, colours, icons and brand guidelines, with the white-led look Jason asked for.')
rep('Care covers plugin, theme and security updates, backups and a monthly report. For a cyber security business, an unpatched website is not an option. After launch, the Essential Eight articles (Intune, Maturity Level 2, Autopilot and LAPS) can come out of your existing 20 hours a month.',
    'Care covers updates, backups and monitoring after launch. New content can come out of your existing monthly hours.')

# ---- sitemap: lead with the navigation, and drop any claim that Duco has agreed the structure
rep('The structure is the one we agreed with you: Solutions split into What we help with and How we work with you, then Industries, Testimonials, Insights, About Duco, Careers and Contact. Every page here is written and built as part of the fee. A few of them need your sign-off before they can go live, and we flag those as we go.',
    'Here is how the new site is organised, starting with the main menu. Every page is written and built as part of the fee, and you approve each one before it goes live.')

# ---- Alice: show the navigation, not just a list of pages
AREAS = [
    ('1', 'Cyber security', [
        'Advisory and governance: risk and maturity assessments, security review and roadmap',
        'Framework alignment: Essential Eight and SMB1001',
        ('Essential Eight', 'its own page, and the hub for the Intune, ML2, Autopilot and LAPS articles'),
        'Managed security: Duco SOC and MDR with Arctic Wolf, managed risk, security awareness, concierge service',
        'CISO service: executive-level cyber leadership without a permanent hire',
        'Start with your devices, linking through to Endpoint Foundation']),
    ('2', 'Cloud, Azure and M365', [
        'Cloud assessments and advisory', 'Migration services', 'Optimisation and FinOps discovery',
        'Managed infrastructure and MSA support', 'M365 services, including SharePoint']),
    ('3', 'ServiceNow', [
        'ServiceNow as a Service: one managed platform on subscription pricing, aimed at SMBs',
        'Implementation', 'Advisory, platform reviews, strategy and roadmaps',
        ('Domain Separation', 'its own page, for multi-entity organisations, government and MSPs'),
        'Modules: IT service management, CRM, field services, operations management, asset management, AI and automation']),
    ('4', 'Data and AI', [
        'AI advisory and readiness assessment', 'Use case workshops and fast start build', 'Agent implementation',
        'Data standardisation', 'AI monitoring and enterprise support', ('Airia', 'partner page')]),
    ('5', 'Managed IT services', [
        'Endpoint and devices: managed endpoint, patching, Intune and Autopilot, hardware, deskside support',
        ('Endpoint Foundation', 'its own page, your productised Intune deployment'),
        'Identity and access: Microsoft Entra ID',
        'Infrastructure and networks: design, MACD and port management, monitoring',
        'Backup and recovery: managed backups']),
    ('6', 'ICT professional services', [
        'Project work', 'M365 and SharePoint', 'End-user devices, Intune and Autopilot',
        'Networks and infrastructure', 'ICT roadmaps and strategy', 'Cyber security projects']),
    ('7', 'Resource augmentation', [
        'Short and long-term engagements',
        'Microsoft, cloud, ServiceNow, cyber security and infrastructure specialists',
        'Support desk and end-user compute', 'Solution architects and senior project managers',
        'Cleared ICT resources']),
    ('8', 'Strategic advisory', [
        'A hub linking to the advisory offer in each area: ICT roadmaps, CISO service, ServiceNow strategy, AI readiness']),
]
REST = [('Industries', ''), ('Testimonials', 'including case studies'), ('Insights', 'blog articles, news'),
        ('About Duco', 'including the team'), ('Careers', ''), ('Contact', 'your current details and enquiry form')]

def area_card(num, name, items):
    lis = []
    for it in items:
        if isinstance(it, tuple):
            lis.append('<li><b style="font-weight:600;color:#2E1A47;">' + it[0] + '</b>'
                       '<span style="color:#6E6380;"> \u00B7 ' + it[1] + '</span></li>')
        else:
            lis.append('<li>' + it + '</li>')
    return ('<div style="display:grid;gap:8px;align-content:start;border-radius:18px;background:rgba(46,26,71,.025);padding:18px 20px;">'
            '<span style="font-size:12px;color:#8E829C;">' + num + '</span>'
            '<b style="font-weight:600;font-size:17px;color:#2E1A47;letter-spacing:-.01em;">' + name + '</b>'
            '<ul style="margin:0;padding-left:16px;display:grid;gap:5px;font-size:13.5px;line-height:1.45;color:#5E5470;">'
            + ''.join(lis) + '</ul></div>')

def group(label, areas):
    return ('<div style="display:grid;gap:12px;">'
            '<span style="font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#6B4E91;">' + label + '</span>'
            '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:10px;">'
            + ''.join(area_card(*a) for a in areas) + '</div></div>')

NAV = ('<div data-reveal="" style="margin:0 0 28px;border-radius:24px;border:1px solid rgba(46,26,71,.08);background:#FFFFFF;'
       'padding:clamp(24px,3vw,34px);display:grid;gap:22px;">'
       '<div style="display:grid;gap:12px;">'
       '<span style="font-size:12px;letter-spacing:.12em;color:#6B4E91;">THE MAIN MENU</span>'
       '<div style="display:flex;flex-wrap:wrap;gap:8px;">'
       + ''.join('<span style="font-size:14px;font-weight:600;color:#2E1A47;background:#F3F0F7;border-radius:999px;padding:8px 14px;">'
                 + x + '</span>' for x in ['Solutions', 'Industries', 'Testimonials', 'Insights', 'About Duco', 'Careers', 'Contact'])
       + '</div></div>'
       + group('Solutions \u00B7 what we help with', AREAS[:4])
       + group('Solutions \u00B7 how we work with you', AREAS[4:])
       + '<div style="display:grid;gap:8px;border-top:1px solid rgba(46,26,71,.07);padding-top:16px;">'
         '<span style="font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#6B4E91;">The rest of the menu</span>'
         '<span style="font-size:14px;color:#5E5470;">'
       + ', '.join(n + (' (' + d + ')' if d else '') for n, d in REST)
       + '. The Our clients list appears on the home page as a logo strip. '
         'The footer carries LinkedIn, your contact details and the privacy policy. The home page closes with an FAQ.</span></div>'
       '</div>')

# The 22 page tiles now sit behind a disclosure directly under the menu, so the menu reads first.
# A checkbox and label do the work: no JavaScript, and the x-dc runtime cannot undo a DOM property
# the way it rewrites attributes. Printing and the PDF always show the list.
TOGGLE = ('<input type="checkbox" id="pgall" data-pagestoggleinput="">'
          '<label for="pgall" data-pagestoggle="" role="button">'
          '<span data-lblclosed="">Show the 22 pages we\u2019ll build</span>'
          '<span data-lblopen="">Hide the page list</span>'
          '<svg data-chev="" width="14" height="14" viewBox="0 0 24 24" fill="none" aria-hidden="true">'
          '<path d="M6 9l6 6 6-6" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
          'stroke-linejoin="round"/></svg></label>')

REVEAL_CSS = """[data-pagestoggleinput]{position:absolute;width:1px;height:1px;opacity:0;margin:0;pointer-events:none}
[data-pagestoggle]{display:inline-flex;align-items:center;gap:10px;margin:0 0 20px;padding:12px 20px;border-radius:999px;border:1px solid rgba(46,26,71,.14);background:#FFFFFF;color:#2E1A47;font-size:15px;font-weight:600;cursor:pointer;transition:background .25s,border-color .25s}
[data-pagestoggle]:hover{background:#F3F0F7;border-color:rgba(107,78,145,.45)}
[data-pagestoggleinput]:focus-visible+[data-pagestoggle]{outline:2px solid #6B4E91;outline-offset:3px}
[data-chev]{transition:transform .25s ease;flex:none}
[data-lblopen]{display:none}
[data-pagesreveal]{display:none}
[data-pagestoggleinput]:checked+[data-pagestoggle] [data-lblclosed]{display:none}
[data-pagestoggleinput]:checked+[data-pagestoggle] [data-lblopen]{display:inline}
[data-pagestoggleinput]:checked+[data-pagestoggle] [data-chev]{transform:rotate(180deg)}
[data-pagestoggleinput]:checked~[data-pagesreveal]{display:block}
@media (prefers-reduced-motion:reduce){[data-chev]{transition:none}}
@media print{[data-pagestoggle]{display:none}[data-pagesreveal]{display:block!important}}
"""
rep('@keyframes fadeUp{', REVEAL_CSS + '@keyframes fadeUp{')

m = re.search(r'(<sc-if value="\{\{ mapProposed \}\}" hint-placeholder-val="\{\{ true \}\}">)', t)
if not m:
    problems.append('REGEX x0 (want 1): sitemap grid anchor for the navigation block')
else:
    end = t.index('</sc-if>', m.start()) + len('</sc-if>')
    t = (t[:m.start()] + NAV + TOGGLE + '<div data-pagesreveal="">'
         + t[m.start():end] + '</div>' + t[end:])
    print('navigation block added, page tiles moved behind the disclosure')

# The copy note ran to 820px against a full-width grid, so it read as a half-finished column.
rep('margin-top:12px;border-radius:24px;background:#F3F0F7;padding:clamp(24px,3vw,36px);display:grid;gap:10px;max-width:820px;',
    'margin-top:28px;border-radius:24px;background:#F3F0F7;padding:clamp(24px,3vw,36px);display:grid;gap:10px;')

# ---- Alice: we write the copy, in her words, and drop the line about assets we already hold
rep('We write the copy for all 22 pages, from your current website, the Essential Eight, Endpoint Foundation and ServiceNow material we have already developed with you, and a keyword plan for each page. Your subject matter experts review the technical pages, and nothing goes live without your approval.',
    'We’ll write the copy for all 22 pages, drawing on your current website, the content we’ve already developed together and a keyword plan tailored to each page. Your subject matter experts will review the technical pages, and you’ll approve all copy before it goes live.')
rx(r'<span style="font-size:16px;color:#3D3449;">You supply the brand assets: logo files in vector format[^<]*</span>', '')

# ---- Alice: everything will need sign-off, so say that once
rep('<b style="font-weight:600;">Pages that need your sign-off</b><span style="font-size:14px;color:#5E5470;">A few pages wait on decisions only Duco can make: the client names on Testimonials and Our clients, and the industries list. They are written and built either way. If a decision is still open at launch we publish that page as soon as it lands, at no extra cost.</span>',
    '<b style="font-weight:600;">Your sign-off</b><span style="font-size:14px;color:#5E5470;">You approve every page before it goes live. Some also wait on decisions only Duco can make, such as the client names on Testimonials and Our clients, and the industries list. If one of those is still open at launch, we publish that page as soon as it lands, at no extra cost.</span>')

# ============================================================================
# 29. Match the terms Duco already executed in August: invoices at 14 days, and
#     60 days' notice to cancel care, hosting and ongoing support. The template
#     carried Purple Giraffe's standard 7 and 30.
# ============================================================================
rep('Invoices are due within 7 days', 'Invoices are due within 14 days')
rep("Care, hosting and ongoing support are billed monthly, with 30 days' notice to cancel",
    "Care, hosting and ongoing support are billed monthly, with 60 days' notice to cancel")
rep("Keeps your new website updated, secure and backed up after launch, on your hosting or ours. Month-to-month with 30 days' notice. Without a care plan, updates, backups and security sit with your team.",
    "Keeps your new website updated, secure and backed up after launch, on your hosting or ours. Month-to-month with 60 days' notice. Without a care plan, updates, backups and security sit with your team.")

# IP: stated to match the agreement Duco executed in August (clause 11.4 keeps ownership with
# Purple Giraffe, 11.5 grants Duco a perpetual, irrevocable, royalty-free licence). Said plainly,
# as a licence, with no reference to the clause and nothing that reopens the point.
rep('The design and content transfer to you on final payment. Licensed third-party items (like themes and fonts) stay under their own licences.',
    'Your copy, brand and images stay yours. The website we build is licensed to you to use for your business for as long as you want it, under the terms of our agreement. Licensed third-party items, like themes and fonts, stay under their own licences.')

# ============================================================================
# 30. Alice, 3 December (second review).
# ============================================================================

# ---- her wording for the copy section, heading and body
rep('<b style="font-weight:600;font-size:18px;color:#2E1A47;">We write the copy</b>',
    '<b style="font-weight:600;font-size:18px;color:#2E1A47;">Website copy aligned with your business goals</b>')
rep('We\u2019ll write the copy for all 22 pages, drawing on your current website, the content we\u2019ve already developed together and a keyword plan tailored to each page. Your subject matter experts will review the technical pages, and you\u2019ll approve all copy before it goes live.',
    'We\u2019ll write all 22 pages drawing on your current website and the content we\u2019ve developed together and a keyword plan for each page. Your subject matter experts will review the technical pages before launch.')

# ---- do not let anything read as a pre-Christmas launch: the build runs in January
rep('Approximately 3 to 4 weeks of build time, starting once the proposal is signed. The timeline pauses while we wait on feedback or approvals. A December start means an indicative launch in late January, after the Christmas shutdown.',
    'Approximately 3 to 4 weeks of build time. The build runs in January, after the Christmas shutdown, with an indicative launch in late January. The timeline pauses while we wait on feedback or approvals.')

# ---- the cover logo loops, so it is not missed; the contents rail keeps the one-shot version
rep('<img src="/proposals/DUCO/duco-logo.svg" alt="Duco" width="350" height="125" style="display:block;height:50px;width:auto;">',
    '<img src="/proposals/DUCO/duco-logo-loop.svg" alt="Duco" width="350" height="125" style="display:block;height:50px;width:auto;">')

print('problems:', len(problems))
for pb in problems: print(' -', pb)
if problems: raise SystemExit('stopping: fix the patterns above')
open('/tmp/claude-0/-home-user-Website-Developement/ac9cc25b-a98c-58bd-850e-51c68d0d8fb0/scratchpad/stage3.json','w').write(json.dumps(t))
print('template now', len(t), 'chars')


# ---------------------------------------------------------------- repack
# Drop any bundled asset the Duco page no longer references (the other client's logo, above all).
# React is loaded through ext_resources, so keep anything the shell references too.
rest = re.sub(r'<script type="__bundler/(manifest|template)">.*?</script>', '', shell, flags=re.S)
used = {uuid for uuid in manifest if uuid in t or uuid in rest}
dropped = sorted(set(manifest) - used)
manifest = {k: v for k, v in manifest.items() if k in used}
print('assets kept', len(manifest), '| dropped', dropped)

out = shell[:mman.start(1)] + json.dumps(manifest, separators=(',', ':')) + shell[mman.end(1):]
m2 = re.search(r'<script type="__bundler/template">(.*?)</script>', out, re.S)
# Escape the slash in </script> the same way the original export does, so the inline
# template JSON cannot close its own script tag.
out = out[:m2.start(1)] + json.dumps(t).replace('</', '<\\/') + out[m2.end(1):]
out = out.replace('<title>Australian Women in Wine · Website proposal · Purple Giraffe</title>',
                  '<title>Duco · Website proposal · Purple Giraffe</title>')

# NOTE: nothing below is written into the shipped page. The generated HTML carries only a
# one-line neutral comment, because Duco's engineers will read view-source.
#
# Duco website proposal (PG-WEB-2026-002). Built from the Purple Giraffe interactive web proposal
# template, with the structure from Alice Fulton-Sherriff's email of 30 November 2026.
#
# The offer, per Kelly on 2 December: do not name the package, the fee is the $6,500 already
# agreed with Duco, and let the scope speak for itself. All 22 pages are included and written by
# us. The value is stated once, in the investment card, and never as a discount.
#
# Still to settle before this link goes to Duco:
#   - the Christmas shutdown dates behind the "indicative launch in late January" line
#   - the issue and validity dates on the cover (currently 1 and 31 December 2026)
#   - Duco's static logo files (the animation is in; the vector logo set is still to come)
#   - whether to reuse the existing Web3Forms key or create a Duco-specific one
#   - the three clashes with the executed August terms: invoices 7 vs 14 days, notice to cancel
#     30 vs 60 days, and IP ownership (clause 11.4) -- Lynda's call
#   - margin: 22 written pages at $6,500 is below our usual rate for this scope, which is
#     Kelly's call and is recorded here so nobody is surprised by it later
#
# Served raw at /proposals/DUCO/ by src/pages/proposals/DUCO/index.astro. The page is noindex and
# stays behind the site password until /proposals/DUCO/ is added to PUBLIC in middleware.js.
HEADER = '<!DOCTYPE html>\n<!-- Duco website proposal PG-WEB-2026-002 \u00B7 Purple Giraffe -->\n'
out = out.replace('<!DOCTYPE html>\n', HEADER, 1)

# The logo animation is a self-contained SVG served from /proposals/DUCO/duco-logo.svg, so the
# page needs no player script: an <img> animates on its own and the app cannot disturb it.
open(OUT, 'w', encoding='utf-8').write(out)
print('wrote', OUT, len(out), 'chars')

# sanity: the component script must still parse
inner = json.loads(json.dumps(t))
m3 = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', inner, re.S)
open('/tmp/claude-0/-home-user-Website-Developement/ac9cc25b-a98c-58bd-850e-51c68d0d8fb0/scratchpad/duco-component.js', 'w').write(m3.group(1))
print('component script', len(m3.group(1)), 'chars')
for word in ['AWIW', 'Women in Wine', 'Symposium', 'Chloé', 'first client', 'awiw']:
    print('%-16s left in page: %d' % (word, out.count(word)))
