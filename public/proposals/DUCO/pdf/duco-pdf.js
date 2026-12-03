/* Duco website proposal PDF (PG-WEB-2026-002), in the Purple Giraffe report template:
   cover with contents, numbered sections, purple-header tables, header line and giraffe footer strip.
   Built in the browser from the options the reader selected, and loaded only when Download PDF is clicked.
   Adapted from the Purple Giraffe web proposal PDF builder. */
(function () {
  var BASE = new URL('./', document.currentScript ? document.currentScript.src : location.href).href;
  var PURPLE = '#2E1A47', HEAD = '#311849', TEXT = '#343433', GREY = '#545454', MUTED = '#948794', ZEBRA = '#F4F1F6', RULE = '#D9D3E0';
  var DOC_TITLE = 'Duco Website Proposal';
  var fmt = function (n) { return '$' + Math.round(n).toLocaleString('en-AU'); };
  var gstOf = function (n) { return Math.round(n * 10) / 100; };
  var fmtc = function (n) {
    var cents = Math.round(n * 100) % 100;
    return '$' + n.toLocaleString('en-AU', { minimumFractionDigits: cents ? 2 : 0, maximumFractionDigits: 2 });
  };
  var plain = function (s) { return String(s).replace(/&middot;/g, '·').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&rarr;/g, '→').replace(/&amp;/g, '&'); };


  // Proposal content. The page passes the reader's selection; everything else is fixed here.
  var PAGE_COUNT = 22, COPY_MODEL = 'pg';
  var URL_LIVE = 'websitedevelopment.purplegiraffetower.com/proposals/DUCO/';
  var SPLIT = [{ label: 'On signing', pct: '25%' }, { label: 'After design', pct: '25%' },
               { label: 'After build', pct: '35%' }, { label: 'At go-live', pct: '15%' }];
  var STAGE_SCHED = [1625, 1625, 2275, 975];
  var PAGES = [
    ['Home', '/', 'Rebuild', ['IT services in Adelaide, and across Australia, said in one line', 'Two routes: What we help with, How we work with you', 'Client and partner logos, testimonial highlights', 'FAQ for IT leaders, with FAQPage schema'], 1],
    ['Cyber security', '/solutions/cyber-security/', 'Rebuild', ['Advisory and governance: risk and maturity assessments, security review and roadmap', 'Framework alignment: Essential Eight and SMB1001', 'Managed security: Duco SOC and MDR with Arctic Wolf, managed risk, security awareness, concierge service', 'CISO service, and a Start with your devices link to Endpoint Foundation'], 1],
    ['Essential Eight', '/solutions/cyber-security/essential-eight/', 'New', ['What the Essential Eight is, and what each maturity level asks for', 'Where Intune and Endpoint Foundation fit, and where their scope stops', 'Hub for the articles on Intune, Maturity Level 2, Autopilot and LAPS'], 1],
    ['Endpoint Foundation', '/solutions/managed-it/endpoint-foundation/', 'New', ['Duco\u2019s productised Intune deployment, explained plainly', 'What is included, what you need to provide, how long it takes', 'Case study proof, with client permission'], 1],
    ['Cloud, Azure and M365', '/solutions/cloud/', 'Rebuild', ['Cloud assessments and advisory', 'Migration, optimisation and FinOps discovery', 'Managed infrastructure and MSA support', 'M365 services, including SharePoint'], 1],
    ['ServiceNow', '/solutions/servicenow/', 'Rebuild', ['ServiceNow as a Service: one managed platform on subscription, for SMBs', 'Implementation, advisory, platform reviews and roadmaps', 'Modules: ITSM, CRM, field services, operations, asset management, AI and automation'], 1],
    ['Domain Separation', '/solutions/servicenow/domain-separation/', 'New', ['Who needs it: multi-entity organisations, government and MSPs', 'Why the domain design has to come before CSM, HRSD, FSM or SecOps', 'How Duco approaches it'], 2],
    ['Data and AI', '/solutions/data-and-ai/', 'Rebuild', ['AI advisory and readiness assessment', 'Use case workshops, fast-start builds and agent implementation', 'Data standardisation, AI monitoring and enterprise support', 'Link to the Airia partner page'], 1],
    ['Airia', '/solutions/data-and-ai/airia/', 'Rebuild', ['Duco and Airia: what the partnership gives clients', 'How Duco implements and supports Airia', 'Enquiry form'], 2],
    ['Managed IT services', '/solutions/managed-it/', 'Rebuild', ['Endpoints and devices: patching, Intune and Autopilot, hardware, deskside support', 'Identity and access with Microsoft Entra ID', 'Infrastructure, networks, monitoring, backup and recovery'], 1],
    ['ICT professional services', '/solutions/professional-services/', 'New', ['Project work: M365 and SharePoint, devices, networks and infrastructure', 'ICT roadmaps and strategy', 'Cyber security projects'], 1],
    ['Resource augmentation', '/solutions/resource-augmentation/', 'Replaces Staff augmentation', ['Short and long-term engagements', 'Microsoft, cloud, ServiceNow, cyber and infrastructure specialists', 'Support desk, solution architects, senior project managers, cleared ICT resources'], 1],
    ['Strategic advisory', '/solutions/strategic-advisory/', 'New', ['One hub for Duco\u2019s advisory offers', 'ICT roadmaps, CISO service, ServiceNow strategy, AI readiness'], 2],
    ['Industries', '/industries/', 'New', ['Government, MSPs, professional services and enterprise', 'What Duco does for each, with links to the right services'], 2],
    ['Testimonials', '/testimonials/', 'Rebuild', ['Video and written testimonials', 'Case studies, named only with client permission'], 2],
    ['Our clients', '/clients/', 'New', ['Current client logos, grouped by industry', 'Links to case studies where clients have approved them'], 2],
    ['Insights', '/insights/', 'Replaces Outputs', ['Articles, news and case studies in one filterable list', 'Named authors from the Duco team'], 1],
    ['Article', '/insights/<post-name>/', 'New', ['One template for articles, news and case studies', 'Author, date, featured image and share links', 'Related posts, with Article schema'], 1],
    ['About Duco', '/about/', 'Rebuild', ['Duco\u2019s story, built in Adelaide', 'The team, with Person schema', 'Partner logos section, also on the home page'], 1],
    ['Careers', '/careers/', 'Rebuild', ['Why join Duco', 'Current roles'], 2],
    ['Contact', '/contact/', 'Rebuild', ['Current contact details and enquiry form', 'LinkedIn link'], 1],
    ['Privacy policy', '/privacy/ (linked in the footer)', 'Tidy', ['What is collected and why', 'Linked from every form'], 1]
  ];
  var REDIRECTS = [
    ['/solutions/managed-it-services/', '/solutions/managed-it/'], ['/solutions/cloud-platform/', '/solutions/cloud/'],
    ['/solutions/servicenow-consultancy/', '/solutions/servicenow/'], ['/solutions/staff-augmentation/', '/solutions/resource-augmentation/'],
    ['/solutions/airia-enterprise-ai-consultancy/', '/solutions/data-and-ai/airia/'], ['/outputs/ and /outputs/<post>/', '/insights/'],
    ['/case-studies/', '/testimonials/'], ['/why-duco/', '/about/'], ['/about/ and /contact/', 'kept \u00B7 same URL'],
    ['/contact/careers/', '/careers/'], ['other pages and posts', 'reviewed with you \u00B7 move or retire']
  ];
  var STAGES = [
    { n: '1. Discovery and setup', when: 'About 3 days', does: ['Kickoff call with Jason and the team to confirm goals, buyers, pages and timing', 'Access to your hosting provider, domain and current website', 'A staging site set up and hidden from search engines', 'Final sitemap and redirect map agreed'], from: 'Access details, your copy, images and brand assets (logo files, icons, and the logo animation file if you have one), and one contact for feedback.' },
    { n: '2. Design', when: 'About 1 week', does: ['Our framework styled to the Duco brand, following your brand guidelines', 'Page templates for every page type: home, service, specialist, article, listing and contact', 'Light and white-led, with Duco\u2019s blue and grey in the top fold and lighter blues marking each section'], from: 'Feedback within 2 business days.' },
    { n: '3. Build and content', when: 'About 1.5 to 2 weeks', does: ['Twenty-two pages built on WordPress from the approved design, including the article template', 'Your copy placed and formatted, with meta titles and descriptions', 'Schema (Organization, Service, FAQPage and Article), forms and tracking set up', 'Two rounds of feedback on the working website'], from: 'Review of the working website, and technical review of the Essential Eight, Endpoint Foundation and Domain Separation pages by your subject matter experts.' },
    { n: '4. Launch and training', when: 'About 3 days', does: ['Redirects switched on and tested', 'Speed, image and mobile optimisation', 'Real-device testing and go-live, then checks within 48 hours', 'Recorded training videos and 30 days of fixes'], from: 'Sign-off to go live.' }
  ];

  function loadPdfMake() {
    if (window.pdfMake) return Promise.resolve(window.pdfMake);
    return new Promise(function (res, rej) {
      var sc = document.createElement('script');
      sc.src = BASE + 'pdfmake.min.js';
      sc.onload = function () { res(window.pdfMake); };
      sc.onerror = function () { rej(new Error('Could not load the PDF tool')); };
      document.head.appendChild(sc);
    });
  }

  var SECTIONS = [
    'Thank you', 'What the new website will give Duco', 'Why our websites are different', 'Our recommendation',
    'Your new website', 'How we\'ll build it', 'Why Purple Giraffe', 'Nothing gets lost in the move',
    'Your investment', 'How we work together', 'Next steps and acceptance', 'Pricing disclaimer'
  ];
  var n = 0;
  function h1(t) { n += 1; return { text: n + '. ' + t, style: 'h1', headlineLevel: 1, pageBreak: 'before' }; }
  function h1Flow(t) { n += 1; return { text: n + '. ' + t, style: 'h1', headlineLevel: 1, margin: [0, 22, 0, 10] }; }
  function h2(t) { return { text: t, style: 'h2', headlineLevel: 2 }; }
  function p(t, o) { return Object.assign({ text: t, style: 'body' }, o || {}); }
  function ul(items) { return { ul: items, style: 'list' }; }
  function cell(t, o) { return Object.assign({ text: t, style: 'td' }, o || {}); }
  function bullets(arr) { return { ul: arr, fontSize: 9, lineHeight: 1.25, color: TEXT }; }
  function table(headers, rows, widths) {
    var body = [headers.map(function (h) { return { text: h, style: 'th' }; })].concat(rows.map(function (r) {
      return r.map(function (c) { return typeof c === 'string' ? cell(c) : c; });
    }));
    return {
      table: { headerRows: 1, widths: widths, body: body, dontBreakRows: true },
      layout: {
        fillColor: function (i) { return i === 0 ? PURPLE : (i % 2 === 0 ? ZEBRA : null); },
        hLineWidth: function () { return 0.5; }, vLineWidth: function () { return 0.5; },
        hLineColor: function (i) { return i <= 1 ? PURPLE : RULE; }, vLineColor: function () { return RULE; },
        paddingLeft: function () { return 6; }, paddingRight: function () { return 6; },
        paddingTop: function () { return 5; }, paddingBottom: function () { return 5; }
      },
      margin: [0, 0, 0, 10]
    };
  }

  function build(sel) {
    n = 0;
    var c = [];
    var sched = sel.sched, labels = SPLIT;
    var dateLine = 'Date: ' + (sel.issueDate || '1 December 2026') + ' · Valid until ' + (sel.validUntil || '31 December 2026');
    var clientCopy = COPY_MODEL === 'pg';

    // Cover
    c.push({ columns: [{ image: 'pgLogo', width: 150 }, { image: 'ducoLogo', width: 170, alignment: 'right', margin: [0, 56, 0, 0] }], margin: [0, 0, 0, 22] });
    c.push({ text: 'Website Proposal', bold: true, fontSize: 36, color: PURPLE, lineHeight: 1, margin: [0, 0, 0, 6] });
    c.push({ text: 'Easier to find. Easier to navigate.', bold: true, fontSize: 13, color: MUTED, margin: [0, 0, 0, 24] });
    var half = Math.ceil(SECTIONS.length / 2), tocRows = [];
    for (var i = 0; i < half; i++) {
      var r = [];
      [i, i + half].forEach(function (k) {
        if (k < SECTIONS.length) {
          r.push({ text: (k + 1 < 10 ? '0' : '') + (k + 1), bold: true, fontSize: 14, color: PURPLE, lineHeight: 1 });
          r.push({ text: SECTIONS[k], fontSize: 10, color: TEXT, margin: [0, 2, 8, 0] });
        } else { r.push({ text: '' }); r.push({ text: '' }); }
      });
      tocRows.push(r);
    }
    c.push({
      table: { widths: ['*'], body: [[{ stack: [
        { text: 'Contents', bold: true, fontSize: 16, color: TEXT, margin: [0, 0, 0, 10] },
        { table: { widths: [26, '*', 26, '*'], body: tocRows }, layout: { hLineWidth: function () { return 0; }, vLineWidth: function () { return 0; }, paddingTop: function () { return 5; }, paddingBottom: function () { return 5; }, paddingLeft: function () { return 0; }, paddingRight: function () { return 0; } } }
      ] }]] },
      layout: { fillColor: function () { return ZEBRA; }, hLineWidth: function () { return 0; }, vLineWidth: function () { return 0; }, paddingLeft: function () { return 16; }, paddingRight: function () { return 16; }, paddingTop: function () { return 14; }, paddingBottom: function () { return 14; } },
      margin: [0, 0, 0, 20]
    });
    c.push({ text: 'Prepared for: Duco', bold: true, fontSize: 9, color: MUTED });
    c.push({ text: 'Proposal: ' + (sel.proposalId || 'PG-WEB-2026-002'), bold: true, fontSize: 9, color: MUTED });
    c.push({ text: dateLine, bold: true, fontSize: 9, color: MUTED });

    // 1. Thank you
    c.push(h1(SECTIONS[0]));
    c.push(p('Thank you for the opportunity to provide this proposal for a new Duco website.', { bold: true, color: PURPLE }));
    c.push(p('The following pages outline our approach to building Duco’s new website and how it addresses the priorities we discussed.'));
    c.push(p('As your outsourced marketing team, we already know Duco well, your services and the clients you want to reach. Building your new website is a natural extension of the work we already do together. Our goal is to support your business as if we are your internal marketing team, we simply don’t sit in your office. “When you win, we win.”'));
    c.push({ text: 'Lynda Schenk', bold: true, color: PURPLE, fontSize: 10, margin: [0, 10, 0, 0] });
    c.push({ text: 'Head Giraffe, Purple Giraffe', color: MUTED, fontSize: 9, margin: [0, 0, 0, 6] });

    // 2. Objective
    c.push(h1Flow(SECTIONS[1]));
    c.push(table(['Outcome', 'What it means for Duco'], [
      ['Clear paths for the people who buy from Duco', 'Routes from the home page for IT managers, CIOs, ServiceNow platform owners and MSPs, organised by what Duco helps with and how Duco works with you.'],
      ['A design that follows the Duco brand', 'Light and white-led, with Duco’s blue and grey in the hero, your current icons and your brand guidelines throughout, plus an animated Duco logo as an option.'],
      ['Specialist expertise front and centre', 'Dedicated pages for specialist services, giving buyers the detail they’re looking for and giving search engines more to find.'],
      ['Found on Google and in AI search', 'Question-led page structure, schema and an Essential Eight content hub, set up for SEO, GEO and AEO from day one.'],
      ['Proof that builds trust', 'Client logos, partner logos, testimonials and case studies (named only with each client’s permission), plus an FAQ on the home page.'],
      ['Secure, accessible and easy to update', 'Built to WCAG 2.2 AA on WordPress, with recorded training videos for your team and security updates on the care plan.']
    ], [160, '*']));

    // 3. Different
    c.push(h1(SECTIONS[2]));
    c.push(h2('A marketing asset, not just a build'));
    c.push(p('Most websites are built by developers to a brief. Ours are planned and built by a team of marketing consultants, so your website works as a marketing asset from day one.'));
    c.push(ul(['Planned around Duco’s buyers and the actions you want them to take', 'Clear routes for IT leaders, platform owners and partners', 'Set up to support your LinkedIn, email and events']));
    c.push(h2('Found on Google and in AI search'));
    c.push(p('Our AI and digital team sets the website up for search from the start, including the AI tools more people now use to shortlist IT providers.'));
    c.push(ul(['Page structure, meta titles and descriptions, and schema for SEO', 'Clear, well-structured answers for GEO and AEO', 'Performance: fast load times, mobile first, images compressed', 'Tracking from launch with GA4, Tag Manager and Search Console']));
    c.push(table(['Term', 'Stands for', 'What it does'], [
      ['SEO', 'Search engine optimisation', 'Helping you rank in Google and Bing.'],
      ['GEO', 'Generative engine optimisation', 'Helping ChatGPT, Perplexity and Google AI Overviews understand, reference and recommend you.'],
      ['AEO', 'Answer engine optimisation', 'Structuring content to directly answer the questions IT leaders ask, like what the Essential Eight requires and where Intune fits.']
    ], [40, 140, '*']));

    // 4. Recommendation
    c.push(h1(SECTIONS[3]));
    c.push(p([{ text: 'Your new website, all twenty-two pages. ', bold: true, color: PURPLE },
      PAGE_COUNT + ' pages on WordPress, styled to the Duco brand, with the copy written by us. Approximately 3 to 4 weeks of build time, once the proposal is signed.']));
    c.push(table(['Why this fits Duco', ''], [
      ['Every page, in one build', 'Twenty-two pages, written and built, with the research and keywords behind each one.'],
      ['We write the copy, to reflect your business objectives', 'Twenty-two pages of Essential Eight, Domain Separation and FinOps copy is a large writing job, and your engineers are busy. We write it from your current site, the material we have already developed with you to reflect your business needs, and a keyword plan for each page. Your subject matter experts review the technical pages before launch.'],
      ['Your brand, not a redesign of it', 'We style our framework to Duco’s logo, colours, icons and brand guidelines, with the white-led look Jason asked for.'],
      ['Care keeps it safe', 'Updates, backups and monitoring after launch.'],
      ['Your retainer keeps it growing', 'New content can come out of Duco’s existing monthly hours. If you want more momentum, Ongoing Support adds dedicated website hours.']
    ], [160, '*']));

    // 5. Sitemap
    c.push(h1(SECTIONS[4]));
    c.push(p('Twenty-two pages, one clear structure. The main menu runs Solutions, Industries, Testimonials, Insights, About Duco, Careers and Contact. Every page is written and built as part of the fee, and you approve each one before it goes live.'));
    c.push(h2('The main menu'));
    c.push(table(['Solutions', 'What sits under it'], [
      [cell('1. Cyber security', { bold: true }), bullets(['Advisory and governance: risk and maturity assessments, security review and roadmap', 'Framework alignment: Essential Eight and SMB1001', 'Essential Eight: its own page, and the hub for the Intune, ML2, Autopilot and LAPS articles', 'Managed security: Duco SOC and MDR with Arctic Wolf, managed risk, security awareness, concierge service', 'CISO service: executive-level cyber leadership without a permanent hire', 'Start with your devices, linking through to Endpoint Foundation'])],
      [cell('2. Cloud, Azure and M365', { bold: true }), bullets(['Cloud assessments and advisory', 'Migration services', 'Optimisation and FinOps discovery', 'Managed infrastructure and MSA support', 'M365 services, including SharePoint'])],
      [cell('3. ServiceNow', { bold: true }), bullets(['ServiceNow as a Service: one managed platform on subscription pricing, aimed at SMBs', 'Implementation', 'Advisory, platform reviews, strategy and roadmaps', 'Domain Separation: its own page, for multi-entity organisations, government and MSPs', 'Modules: IT service management, CRM, field services, operations management, asset management, AI and automation'])],
      [cell('4. Data and AI', { bold: true }), bullets(['AI advisory and readiness assessment', 'Use case workshops and fast start build', 'Agent implementation', 'Data standardisation', 'AI monitoring and enterprise support', 'Airia: partner page'])],
      [cell('5. Managed IT services', { bold: true }), bullets(['Endpoint and devices: managed endpoint, patching, Intune and Autopilot, hardware, deskside support', 'Endpoint Foundation: its own page, your productised Intune deployment', 'Identity and access: Microsoft Entra ID', 'Infrastructure and networks: design, MACD and port management, monitoring', 'Backup and recovery: managed backups'])],
      [cell('6. ICT professional services', { bold: true }), bullets(['Project work', 'M365 and SharePoint', 'End-user devices, Intune and Autopilot', 'Networks and infrastructure', 'ICT roadmaps and strategy', 'Cyber security projects'])],
      [cell('7. Resource augmentation', { bold: true }), bullets(['Short and long-term engagements', 'Microsoft, cloud, ServiceNow, cyber security and infrastructure specialists', 'Support desk and end-user compute', 'Solution architects and senior project managers', 'Cleared ICT resources'])],
      [cell('8. Strategic advisory', { bold: true }), bullets(['A hub linking to the advisory offer in each area: ICT roadmaps, CISO service, ServiceNow strategy, AI readiness'])]
    ], [120, '*']));
    c.push(p('The rest of the menu: Industries, Testimonials (including case studies), Insights (articles, news and case studies), About Duco (including the team), Careers, and Contact (your current details and an enquiry form). The Our clients page is linked from Testimonials, About Duco and the home page logo strip. The footer carries LinkedIn, your contact details and the privacy policy. The home page opens with an FAQ.', { style: 'small' }));
    c.push(h2('Every page we will build'));
    var rows = function () {
      return PAGES.map(function (pg) {
        return [cell(pg[0], { bold: true }), cell(pg[1]), bullets(pg[3]), cell(pg[2])];
      });
    };
        c.push(table(['Page', 'Address', 'What’s on it', 'Status'], rows(), [82, 92, '*', 62]));
    c.push(h2('Your copy'));
    c.push(p(clientCopy
      ? 'We’ll write the copy for all 22 pages, drawing on your current website, the content we’ve already developed together and a keyword plan tailored to each page. Your subject matter experts will review the technical pages, and you’ll approve all copy before it goes live.'
      : 'Duco supplies the copy for each page, starting from your current website and the material we’ve already developed together (Essential Eight, Endpoint Foundation, Domain Separation). We place it into the new design, format it for the web with headings, links and meta titles and descriptions, and flag anything that needs your attention. Technical pages are reviewed by your subject matter experts before launch. If you’d like us to write or rework the copy for SEO, GEO and AEO, this is an optional item in the investment.'));

    // 6. Process
    c.push(h1(SECTIONS[5]));
    c.push(p('Four stages, approximately 3 to 4 weeks. A December start means an indicative launch in late January, after the Christmas shutdown. Timing starts once we have signed agreement to proceed. Purple Giraffe will provide updates across the stages identified below. The timeline pauses while we wait on Duco’s feedback or approvals.'));
    c.push(table(['Stage', 'What happens', 'From Duco', 'Invoiced'], STAGES.map(function (s, i) {
      var inv = i < STAGE_SCHED.length
        ? cell([{ text: labels[i].label + ' ' + labels[i].pct + '\n' }, { text: fmt(STAGE_SCHED[i]), bold: true }])
        : cell('Included');
      return [
        cell([{ text: s.n + '\n', bold: true }, { text: s.when + ' of build time', color: MUTED }]),
        bullets(s.does), cell(s.from), inv
      ];
    }), [92, '*', 100, 70]));
    c.push(h2('The full scope, phase by phase'));
    c.push(table(['Phase', 'Included'], [
      [cell('Strategy', { bold: true }), bullets(['Planning around Duco’s objectives, so the website works visually and in its content', 'User pathways and a sitemap that set the page structure, layout and flow of content', 'A dedicated project contact for the whole project'])],
      [cell('Design', { bold: true }), bullets(['Home page and internal page templates based on the agreed sitemap', 'Works on phone, tablet and computer', 'Duco branding and icons throughout, following your brand guidelines', 'Quick links to the main areas: What we help with, How we work with you, Insights and Contact', 'Duco’s own photography, or licensed stock at cost if needed'])],
      [cell('Development', { bold: true }), bullets(['WordPress, so your team can update pages and insights through a simple login', 'On-page SEO: titles, meta descriptions, headings and schema', 'GEO and AEO: clear answers and structured content AI tools understand', 'GA4, Google Tag Manager and Search Console', 'Enquiry forms emailed to you and stored as a safeguard', 'LinkedIn in the footer, and click to call on mobile', 'Accessibility to WCAG 2.2 AA'])],
      [cell('Deployment', { bold: true }), bullets(['Copy placed on all pages', 'Built on staging and moved live on your approval', 'Tested on current Chrome, Safari, Edge and Firefox', 'Permanent redirects from your current addresses', 'Recorded training videos and 30 days of fixes'])]
    ], [80, '*']));

    // 7. Why Purple Giraffe
    c.push(h1(SECTIONS[6]));
    c.push(p('Purple Giraffe was founded in 2014 when marketing expert Lynda Schenk saw the growing need for outsourced marketing consultants. Now with offices in South Australia, Western Australia and Queensland, Purple Giraffe offers end-to-end outsourced marketing consulting services to our clients. We’re strategically driven, and we adapt our offering to suit each client’s needs, with their specific target market in mind.'));
    c.push({ image: 'team', fit: [451, 190], alignment: 'center', margin: [0, 2, 0, 12] });
    c.push(h2('Your project team'));
    c.push({ unbreakable: true, columns: [{ image: 'alice', width: 58 }, { stack: [
      { text: 'Alice Fulton-Sherriff', bold: true, fontSize: 10.5, color: PURPLE },
      { text: 'Marketing Consultant', fontSize: 8.5, color: MUTED, margin: [0, 1, 0, 4] },
      { text: 'Alice is a marketing professional with more than a decade of experience helping businesses grow their reach, across industries including tourism, hospitality, wine, finance, healthcare, construction and trades, and IT. She already works closely with Duco, and her expertise spans digital marketing, paid and organic social, content, events and business development, including SEO, AEO, and Google and Meta Ads.', style: 'small' }
    ], margin: [12, 0, 0, 0] }], margin: [0, 0, 0, 12] });
    c.push({ unbreakable: true, columns: [{ image: 'suba', width: 58 }, { stack: [
      { text: 'Suba Thiyagarajah', bold: true, fontSize: 10.5, color: PURPLE },
      { text: 'AI and Digital Solutions Consultant', fontSize: 8.5, color: MUTED, margin: [0, 1, 0, 4] },
      { text: 'Suba brings over eight years of experience across digital project management, operations and AI. He has built and scaled delivery teams across the UK, Sri Lanka and Australia, with depth in the health and medical sector. At Purple Giraffe, Suba leads the way on AI and digital solutions for both the team and our clients, turning complex challenges into simple, practical solutions, whether that is implementing AI, delivering website projects or improving systems.', style: 'small' }
    ], margin: [12, 0, 0, 0] }], margin: [0, 0, 0, 12] });
    c.push(h2('What our clients say'));
    c.push(table(['Client', 'What they said'], [
      ['Riverland Wine', '“They do everything to a very high quality. They get things done.”'],
      ['Michael Jones, Clarke Energy', '“Since working with Purple Giraffe, our brand awareness has been raised with more people knowing who we are and what we are capable of. Purple Giraffe are responsive, they are professional, and they deliver.”'],
      ['Antoinette Brophy, Director, O’Neills International Sports Australia', '“They are the complete outsourced marketing department without the payroll costs. Their unbiased advice, strategic thinking and organisational support are invaluable.”']
    ], [100, '*']));
    var vids = [['Purple Giraffe testimonial highlights', 'https://vimeo.com/848960312/b4deaee89b'], ['Magain', 'https://vimeo.com/1161264603/415b14a6fb'], ['Treasure Boxes', 'https://vimeo.com/1123788160/a758795ade'], ['ARAS', 'https://vimeo.com/1116673613/370a7cb05d'], ['PRG Strategic Advisors', 'https://vimeo.com/1115071689/511a2dda3f']];
    c.push({ ul: vids.map(function (v) { return { text: [{ text: v[0], bold: true, color: PURPLE, link: v[1] }, { text: ': watch the video testimonial', link: v[1] }] }; }), style: 'list' });

    // 8. Protect
    c.push(h1(SECTIONS[7]));
    c.push(p('Duco’s current website already has pages that Google indexes and partners link to: your solution pages, case studies and articles. Every address is reviewed with you: it moves to its new home with a permanent redirect, or, where a page may no longer be needed, we agree together whether to move it into the new design or retire it.'));
    c.push(table(['Current address', 'What happens'], REDIRECTS.map(function (r) {
      var to = plain(r[1]);
      return [cell(plain(r[0])), cell(to.charAt(0) === '/' ? 'Permanent redirect to ' + to : to.charAt(0).toUpperCase() + to.slice(1))];
    }), [200, '*']));
    c.push(p('Current addresses taken from the pages Google ranks today (Semrush, Australia, 1 December 2026). The full list is agreed with you in stage 1.', { style: 'small' }));

    // 9. Investment
    c.push(h1(SECTIONS[8]));
    c.push(p('The fee and the options below are the ones selected in the online proposal. All prices are in Australian dollars and exclude GST unless shown otherwise.'));
    c.push(h2('One-off'));
    var one = [[cell([{ text: sel.pkg.name, bold: true }, { text: '\n' + PAGE_COUNT + ' pages · WordPress · approximately 3 to 4 weeks of build time. All 22 pages written and built, with research and keywords for every page, two rounds on the working site, schema, tracking, training and 30 days of fixes.', color: MUTED }]), cell('1'), cell(fmt(sel.pkg.price), { alignment: 'right' })]];
    sel.extras.forEach(function (x) {
      one.push([cell([{ text: x.name, bold: true }, { text: '\n' + fmt(x.price) + ' ' + x.unit + ', ex GST', color: MUTED }]), cell(String(x.qty)), cell(fmt(x.amt), { alignment: 'right' })]);
    });
    if (!sel.extras.length) one.push([cell('No extras selected', { color: MUTED }), cell(''), cell('$0', { alignment: 'right' })]);
    one.push([cell('One-off total, ex GST', { bold: true, color: PURPLE }), cell(''), cell(fmt(sel.oneOff), { bold: true, color: PURPLE, alignment: 'right' })]);
    one.push([cell('GST'), cell(''), cell(fmtc(gstOf(sel.oneOff)), { alignment: 'right' })]);
    one.push([cell('One-off total, inc GST', { bold: true }), cell(''), cell(fmtc(sel.oneOff + gstOf(sel.oneOff)), { bold: true, alignment: 'right' })]);
    c.push(table(['Item', 'Qty', 'Amount'], one, ['*', 30, 80]));
    c.push(h2('Monthly'));
    var mon = [];
    function mrow(label, item, none) {
      if (!item) { mon.push([cell([{ text: label, bold: true }, { text: '\n' + none, color: MUTED }]), cell('$0', { alignment: 'right' })]); return; }
      mon.push([cell([{ text: label + ': ' + item.name, bold: true }, { text: '\n' + (item.items || []).join('; '), color: MUTED }]), cell(fmt(item.m) + '/mth', { alignment: 'right' })]);
    }
    mrow('Hosting', sel.host, 'Keeping your current hosting provider. The hosting environment stays with you and your provider.');
    mrow('Care plan', sel.care, 'No care plan selected. Updates, backups and security sit with your team.');
    mrow('Ongoing support', sel.sup, 'None selected. Website content can come out of your existing 20-hour monthly marketing package. One-off changes are $185 per hour ex GST (1 hour minimum), or $930 ex GST for a 5-hour block used within 3 months.');
    mon.push([cell('Monthly total, ex GST', { bold: true, color: PURPLE }), cell(fmt(sel.monthly) + '/mth', { bold: true, color: PURPLE, alignment: 'right' })]);
    mon.push([cell('Monthly total, inc GST', { bold: true }), cell(fmtc(sel.monthly + gstOf(sel.monthly)) + '/mth', { bold: true, alignment: 'right' })]);
    c.push(table(['Service', 'Amount'], mon, ['*', 90]));
    c.push(h2('Build payments'));
    c.push(table(labels.map(function (l) { return l.label + ' (' + l.pct + ')'; }),
      [sched.map(function (v) { return cell(fmt(v), { bold: true, color: PURPLE, fontSize: 11 }); })],
      labels.map(function () { return '*'; })));
    c.push(p('Third-party running costs (like domains and premium plugins) are paid directly by you, as is the Maison Neue web font licence if it is used. To start, we’ll need access to your hosting account or hosting provider. Care, hosting and ongoing support are billed monthly, with 60 days’ notice to cancel.', { style: 'small' }));

    // 10. Terms
    c.push(h1(SECTIONS[9]));
    c.push(p('Clear terms. No surprises.', { bold: true, color: PURPLE }));
    c.push(table(['Term', 'What it means'], [
      ['Review rounds', 'Two rounds of feedback on the working site. Extra rounds are $370 (ex GST) each.'],
      ['Feedback', 'One person on your side consolidates feedback and returns it within 2 business days per round. Delays move the timeline, not the price.'],
      ['Timeline', 'Approximately 3 to 4 weeks of build time, starting once the proposal is signed. The timeline pauses while we wait on feedback or approvals.'],
      ['Defects and changes', 'A defect is something that doesn’t work or doesn’t match what was approved, and we fix it free. A change is anything new, and we quote it before starting.'],
      ['Warranty', '30 days of fixes after launch.'],
      ['Looking after it after launch', 'We fix defects free for 30 days after launch. After that, if you look after hosting, updates and backups yourself, Purple Giraffe is not responsible for problems that come from the hosting environment or from updates we have not made. We are always happy to help, quoted at our hourly rate or out of your marketing hours.'],
      ['You own your accounts', 'Your domain, analytics and other accounts stay in your name. We get access, never ownership.'],
      ['Ownership of your site', 'Your copy, brand and images stay yours. For the website itself, the agreement already in place applies: Purple Giraffe owns what we create, and Duco holds a perpetual, royalty-free licence to use it for your own business, for as long as you want it (clause 11). Licensed third-party items, like themes and fonts, stay under their own licences.'],
      ['Your content', (clientCopy ? 'Purple Giraffe writes the copy and Duco supplies images and brand assets.' : 'Duco supplies the copy and images. We place and format them, and flag anything that needs your attention.') + ' Technical claims (for example Essential Eight scope) are confirmed by your subject matter experts before launch.'],
      ['Case study', 'We would like to feature the new website as a Purple Giraffe case study once it launches, and we have built that into this price. You approve the wording and the images before anything is published.'],
      ['Your sign-off', 'You approve every page before it goes live. Some also wait on decisions only Duco can make, such as the client names on Testimonials and Our clients, and the industries list. If one of those is still open at launch, we publish that page as soon as it lands, at no extra cost.'],
      ['Training and handover', 'Recorded training videos for your team, and every login and account handed over at launch.']
    ], [130, '*']));

    // 11. Next steps and acceptance
    c.push(h1(SECTIONS[10]));
    c.push({ ol: ['Accept below.', 'We add the website project to your existing agreement with Purple Giraffe (signed September 2026), so there’s no new contract to read.', 'We book your kickoff call with Jason and the team.'], style: 'list' });
    var line = function (label, val) {
      return { stack: [
        { text: label, fontSize: 8, color: MUTED, bold: true },
        { text: val || ' ', fontSize: 10.5, color: PURPLE, margin: [0, 8, 0, 3] },
        { canvas: [{ type: 'line', x1: 0, y1: 0, x2: 205, y2: 0, lineWidth: 0.6, lineColor: MUTED }] }
      ], margin: [0, 0, 0, 16] };
    };
    c.push({ unbreakable: true, stack: [
      h2('Acceptance'),
      p('By signing, you confirm you have read and accept this proposal, the selection in section 9 and the pricing disclaimer. Sign and return this page to marketing@purplegiraffe.com.au, or accept online at ' + URL_LIVE),
      { columns: [line('Name', sel.f.name), line('Position', sel.f.position)], columnGap: 24, margin: [0, 8, 0, 0] },
      { columns: [line('Organisation', (sel.f.org || 'Duco')), line('Date')], columnGap: 24 },
      { columns: [line('Signature'), { text: '' }], columnGap: 24 },
      p('Questions first? Call 08 8425 2970 or email marketing@purplegiraffe.com.au.', { style: 'small' })
    ] });

    // 12. Disclaimer
    c.push(h1(SECTIONS[11]));
    c.push(h2('This proposal does not include'));
    c.push(ul(['Any variations to the scope set out in this proposal. All variations or additional fees will be quoted as a fixed price or hourly rate that you agree to in writing before any work starts', 'Graphic design such as infographics or iconography. This can be part of an outsourced marketing package or quoted as a standalone project', 'Any once-off or ongoing fees for third-party applications or website running costs (for example premium themes, plugins, domain registration, payment gateway fees and business email)', 'Any costs from delays caused by faults or defects in a third-party service', 'Any costs to Purple Giraffe from interruptions caused by the client’s action or inaction', 'Custom web applications, portals, multilingual websites or complex platform migrations']));
    c.push(h2('You’ll need to provide'));
    c.push(ul(['Copy for your terms and conditions and privacy policy', 'All branding, images and video for the website, including logo files in vector format and your current icon set', 'Your existing service material for us to write the copy from', 'The logo animation file, if one exists, for the animated header and home page graphic', 'Access to your domain, hosting and existing website accounts (these stay in your name)', 'One person to consolidate website feedback, returned within 2 business days per review round', 'Technical review of the Essential Eight, Endpoint Foundation and Domain Separation pages by your subject matter experts']));
    c.push(h2('Billing'));
    c.push(ul(['Website projects are billed in ' + (labels.length === 3 ? 'three' : 'four') + ' parts: ' +
      labels.map(function (l) { return l.pct + ' ' + l.label.toLowerCase(); }).join(', ') + '. Invoices are due within 14 days',
      'Care, hosting and ongoing support are billed monthly, with 60 days’ notice to cancel']));
    c.push(h2('Typical running costs paid directly by you'));
    c.push(p('Indicative, so check current pricing: domain about $15 to $30 a year; premium plugins, budget $0 to $200 a month; Maison Neue web font licence, if used, quoted by the foundry. Card fees depend on your payment gateway.'));
    c.push({ text: [{ text: 'When you win, ' }, { text: 'we win.', color: MUTED }], bold: true, fontSize: 18, color: PURPLE, margin: [0, 24, 0, 0] });

    // Keep small tables whole, and keep a subheading with the table under it.
    var out = [];
    for (var k = 0; k < c.length; k++) {
      var node = c[k], next = c[k + 1];
      var small = function (x) { return x && x.table && x.table.body && x.table.body.length <= 7; };
      if (node && node.style === 'h2' && small(next)) { out.push({ unbreakable: true, stack: [node, next] }); k++; continue; }
      if (small(node) && node.table.headerRows) { out.push({ unbreakable: true, stack: [node] }); continue; }
      out.push(node);
    }
    return out;
  }

  function docDefinition(sel) {
    return {
      pageSize: 'A4',
      pageMargins: [72, 72, 72, 90],
      info: { title: 'Website proposal for Duco', author: 'Purple Giraffe', subject: (sel.proposalId || 'PG-WEB-2026-002') },
      defaultStyle: { font: 'Body', fontSize: 10, color: TEXT, lineHeight: 1.3 },
      styles: {
        h1: { bold: true, fontSize: 16, color: PURPLE, margin: [0, 0, 0, 10] },
        h2: { bold: true, fontSize: 12, color: MUTED, margin: [0, 8, 0, 6] },
        body: { fontSize: 10, color: TEXT, lineHeight: 1.35, margin: [0, 0, 0, 8] },
        small: { fontSize: 8.5, color: GREY, lineHeight: 1.3 },
        list: { fontSize: 10, color: TEXT, lineHeight: 1.35, margin: [0, 0, 0, 8] },
        th: { bold: true, fontSize: 9, color: '#FFFFFF' },
        td: { fontSize: 9, color: TEXT, lineHeight: 1.25 }
      },
      images: { pgLogo: BASE + 'pg-logo-stacked.png', ducoLogo: BASE + 'duco-logo.png', team: BASE + 'team.jpg', suba: BASE + 'suba.jpg', alice: BASE + 'alice.jpg', strip: BASE + 'footer-strip.png' },
      header: function (page) {
        if (page === 1) return null;
        return { text: [{ text: DOC_TITLE, color: GREY }, { text: '  |  ', color: MUTED }, { text: 'Purple Giraffe', color: GREY }, { text: '  |  ', color: MUTED }, { text: 'page ' + (page - 1), color: HEAD }], bold: true, fontSize: 8.5, alignment: 'right', margin: [72, 34, 40, 0] };
      },
      background: function (page) {
        if (page === 1) return { text: 'Confidential: prepared for Duco', fontSize: 8, color: TEXT, absolutePosition: { x: 72, y: 790 } };
        return { image: 'strip', width: 610, absolutePosition: { x: 0, y: 778 } };
      },
      pageBreakBefore: function (node, following) { return !!node.headlineLevel && following.length === 0; },
      content: build(sel)
    };
  }

  window.DUCOPDF = function (sel) {
    return loadPdfMake().then(function (pdfMake) {
      pdfMake.fonts = { Body: { normal: BASE + 'NordiquePro-Regular.otf', bold: BASE + 'NordiquePro-Semibold.otf', italics: BASE + 'NordiquePro-Regular.otf', bolditalics: BASE + 'NordiquePro-Semibold.otf' } };
      var doc = pdfMake.createPdf(docDefinition(sel));
      return new Promise(function (res) { doc.download('Duco-website-proposal-Purple-Giraffe.pdf', res); });
    });
  };
  window.DUCOPDF.definition = docDefinition;
})();
