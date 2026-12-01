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

HEADER = '''<!DOCTYPE html>
<!-- Duco website proposal (PG-WEB-2026-002). Built from the Purple Giraffe interactive web proposal
     template, with the structure from Alice Fulton-Sherriff's email of 30 November 2026.
     Served raw at /proposals/DUCO/ by src/pages/proposals/DUCO/index.astro.
     Still to settle before this link goes to Duco: the $6,500 case study price and its wording,
     who writes the copy, the payment split, the issue and validity dates, and the Duco logo files.
     The page is noindex and stays behind the site password until /proposals/DUCO/ is added to
     PUBLIC in middleware.js. -->
'''
out = out.replace('<!DOCTYPE html>\n', HEADER, 1)
open(OUT, 'w', encoding='utf-8').write(out)
print('wrote', OUT, len(out), 'chars')

# sanity: the component script must still parse
inner = json.loads(json.dumps(t))
m3 = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', inner, re.S)
open('/tmp/claude-0/-home-user-Website-Developement/ac9cc25b-a98c-58bd-850e-51c68d0d8fb0/scratchpad/duco-component.js', 'w').write(m3.group(1))
print('component script', len(m3.group(1)), 'chars')
for word in ['AWIW', 'Women in Wine', 'Symposium', 'Chloé', 'first client', 'awiw']:
    print('%-16s left in page: %d' % (word, out.count(word)))
