"""Build the inner pages of the TejoraAI website.

Run from the repository root:  python tools/build_pages.py

Writes services/, work/, about/, pricing/, contact/, terms/ and refunds/ pages plus sitemap.xml. Every page shares
the same head, header and footer, so edit the content below and run again.
The home page (index.html) is edited by hand.
"""
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://tejoraai.thequickhire.in"
BRAND = "TejoraAI"
LEGAL = "TEJORA AI TECHNOLOGIES"
EMAIL = "skynext221@gmail.com"
WHATSAPP = "https://wa.me/918987767301?text=Hello%20TEJORA%20AI%20TECHNOLOGIES,%20I%20would%20like%20to%20discuss%20a%20project."
LINKEDIN = "https://www.linkedin.com/company/skynext-ai/"
TODAY = date.today().isoformat()
ORG_ID = f"{SITE}/#organization"

# ---------------------------------------------------------------- services --
SERVICES = [
    {
        "slug": "website-development",
        "nav": "Website development",
        "title": "Website Development Company in India | TejoraAI",
        "description": "TejoraAI builds fast, SEO-ready business websites and landing pages in India: design, development, hosting setup, Google Search Console and launch.",
        "h1": 'Website development company for <span>businesses that want leads.</span>',
        "lead": "We design and build fast, search-ready business websites and landing pages: from the first sitemap to a live site on your own domain, indexed in Google.",
        "service_type": "Website development",
        "intro": [
            "A business website has one job: help the right customer find you and contact you. We build sites that load quickly on mobile, explain your offer in plain language, and are set up properly for Google from day one: titles, descriptions, sitemaps, structured data and Search Console.",
            "We work with startups, local businesses and product teams. You get the source code, and the site runs on your own domain and accounts.",
        ],
        "includes": [
            "Business websites, company profiles and landing pages",
            "Responsive design that works on phones first",
            "On-page SEO: titles, meta descriptions, headings and internal links",
            "Structured data (Organization, Service, Breadcrumb) for Google",
            "Sitemap, robots.txt and Google Search Console setup",
            "Contact forms, WhatsApp and email enquiry buttons",
            "Domain and DNS setup (GoDaddy and others) with HTTPS",
            "Low-cost hosting such as GitHub Pages, Firebase Hosting or Vercel",
        ],
        "stack": ["HTML/CSS", "JavaScript", "React", "Next.js", "Vite", "Tailwind CSS", "Firebase Hosting", "Vercel", "GitHub Pages"],
        "proof": ["quickhire", "just1shop"],
        "faqs": [
            ("How long does a business website take?", "A focused business website usually takes a few weeks once the content is agreed. Larger sites with many pages or integrations take longer. We share a written timeline after the first call."),
            ("Will my website show up on Google?", "We set up everything Google needs to find and understand the site: sitemap, structured data, Search Console and fast pages. Google decides rankings and timing, so nobody can honestly guarantee a position, but a well-built site gives you the best start."),
            ("Do I own the website and the code?", "Yes. The site runs on your domain and accounts, and you receive the full source code."),
            ("Can you redesign my existing website?", "Yes. We can rebuild an existing site, move it to a new domain without losing search visibility, and improve its speed and SEO."),
            ("How much does a website cost?", "It depends on the number of pages, design work and integrations. Tell us what you need and we will send a clear estimate before any work starts."),
        ],
    },
    {
        "slug": "mobile-app-development",
        "nav": "Mobile app development",
        "title": "Mobile App Development Company in India | TejoraAI",
        "description": "Android and cross-platform mobile app development by TejoraAI: shopping apps, business apps and SaaS companions with payments, logins and Play Store release.",
        "h1": 'Mobile app development for <span>Android and the web.</span>',
        "lead": "We build mobile apps that customers actually use: shopping and ordering apps, business tools and companion apps for SaaS products, released on the Google Play Store.",
        "service_type": "Mobile app development",
        "intro": [
            "Most businesses need one product that works on the web and on phones. We build apps with a shared codebase where it makes sense, so you launch faster and maintain less code, and native features where they matter.",
            "We have shipped Android apps for our own products, including a quick-commerce grocery app and a business bookkeeping app, so we know the full path from build to Play Store listing.",
        ],
        "includes": [
            "Android apps and cross-platform apps from one codebase",
            "Progressive web apps (PWA) and Trusted Web Activity apps",
            "Login with phone OTP or Google",
            "Online payments with UPI, cards and net banking",
            "Push notifications and order or status updates",
            "Admin and owner dashboards for managing the app",
            "Google Play Store listing and release",
            "Ongoing updates and maintenance",
        ],
        "stack": ["React", "TypeScript", "Capacitor", "Android", "PWA", "Firebase", "Python", "FastAPI", "Cashfree"],
        "proof": ["just1shop", "khatakaro"],
        "faqs": [
            ("Do you build Android or iOS apps?", "We focus on Android and the web, which covers most users in India. Because we build with cross-platform tools, an iOS version can be added from the same codebase when you need it."),
            ("Can my app accept online payments?", "Yes. We integrate payment gateways for UPI, cards and net banking, including order and refund flows."),
            ("Will you publish the app on the Play Store?", "Yes. We prepare the build, listing and policy requirements, and publish under your own developer account."),
            ("Can the app and website share one backend?", "Yes, and we recommend it. One backend keeps orders, users and data in sync across the app, website and admin dashboard."),
            ("How much does an app cost?", "It depends on features, integrations and design. We start with the smallest version that is useful to your customers and give you a clear estimate for it."),
        ],
    },
    {
        "slug": "ai-development",
        "nav": "AI development & AI agents",
        "title": "AI Development Company: AI Agents & LLM Apps | TejoraAI",
        "description": "TejoraAI builds practical AI: AI agents, LLM-powered apps, document and bill scanning, AI chatbots and Telegram bots that do real work for your business.",
        "h1": 'AI development and AI agents <span>that do real work.</span>',
        "lead": "We build practical AI features and AI agents: tools that read documents, screen information, answer questions and take actions inside your existing workflow.",
        "service_type": "Artificial intelligence development",
        "intro": [
            "Useful AI starts with a specific job, not a chatbot for its own sake. We find the repetitive, high-volume task in your business, such as reading bills, screening resumes or answering the same questions, and build an AI system that handles it reliably, with people kept in control.",
            "Our own products use AI in production: QuickHire AI scores and shortlists candidates, and KhataKaro reads bills from photos so shop owners do not type entries by hand.",
        ],
        "includes": [
            "AI agents that plan and complete multi-step tasks",
            "LLM-powered features inside your website or app",
            "Document, invoice and bill scanning with AI vision",
            "Resume screening, scoring and matching",
            "AI chatbots and assistants on WhatsApp, Telegram or the web",
            "Search and answers over your own documents and data",
            "Safety checks, cost controls and human review steps",
            "Integration with your CRM, sheets, email and databases",
        ],
        "stack": ["Python", "FastAPI", "Google Gemini", "OpenAI", "LLM APIs", "AI vision", "Telegram Bot API", "n8n", "Google Cloud Run"],
        "proof": ["quickhire", "khatakaro"],
        "faqs": [
            ("What kind of AI can you build for my business?", "Anything where a well-defined task repeats often: reading and extracting data from documents, screening or ranking applications, answering customer questions, drafting replies, and agents that move information between your tools."),
            ("Which AI models do you use?", "We choose the model per task based on quality, speed and cost, and use providers such as Google Gemini and OpenAI through their APIs. Your product is not locked to one provider."),
            ("Is my data safe with AI?", "We send only the data a task needs, keep API keys on the server, and add review steps for decisions that matter. We can also explain exactly what is sent to which provider."),
            ("What is an AI agent?", "An AI agent is software that can plan steps and use tools, such as searching, reading a file or updating a record, to finish a task, instead of only replying to a message."),
            ("Can you add AI to my existing software?", "Yes. Most of our AI work adds a focused AI feature to an existing website, app or workflow."),
        ],
    },
    {
        "slug": "workflow-automation",
        "nav": "Workflow automation (n8n)",
        "title": "Workflow Automation & n8n Automation Services | TejoraAI",
        "description": "Business workflow automation with n8n and Python by TejoraAI: connect your apps, sheets, email, WhatsApp and Telegram, and remove repetitive manual work.",
        "h1": 'Workflow automation with n8n <span>and custom code.</span>',
        "lead": "We connect the tools you already use and automate the repetitive steps between them, so data moves on its own and your team gets alerts instead of chores.",
        "service_type": "Business process automation",
        "intro": [
            "Copying data between sheets, sending the same follow-ups and checking several apps every morning all add up. We map how the work happens today, then automate it with n8n workflows or small Python services, whichever is simpler to run and maintain.",
            "We host automations on reliable, low-cost platforms such as Railway and Google Cloud, with logging and alerts so you know when something needs attention.",
        ],
        "includes": [
            "n8n workflow design, hosting and maintenance",
            "Connecting CRMs, Google Sheets, email and databases",
            "WhatsApp, Telegram and email notifications",
            "Scheduled jobs such as daily reports and alerts",
            "Lead capture and follow-up automation",
            "Order, invoice and data-entry automation",
            "AI steps inside workflows for reading and sorting data",
            "Monitoring, logs and error alerts",
        ],
        "stack": ["n8n", "Python", "Railway", "Google Cloud", "Google Sheets", "Gmail", "Telegram Bot API", "Webhooks", "REST APIs"],
        "proof": ["automation", "khatakaro"],
        "faqs": [
            ("What is n8n?", "n8n is a workflow automation platform that connects apps and services through visual workflows. It can be self-hosted, which keeps running costs low and your data under your control."),
            ("Which tasks can be automated?", "Any repeatable task with clear rules: moving data between apps, sending notifications, creating reports, following up on leads, and processing orders or forms."),
            ("n8n or custom code: which is better?", "n8n is quicker to build and easy to change for connecting apps. Custom Python is better for heavy processing or unusual logic. We often combine both."),
            ("What happens if an automation fails?", "We add logging and alerts, so failures are reported to you straight away instead of being missed."),
            ("Can you maintain our automations?", "Yes. We can host, monitor and update your workflows as your tools and processes change."),
        ],
    },
    {
        "slug": "custom-software-saas-development",
        "nav": "Custom software & SaaS",
        "title": "Custom Software & SaaS Development Company | TejoraAI",
        "description": "TejoraAI builds custom software and SaaS products: web apps, dashboards, ERP and billing tools, subscriptions and payments, from MVP to production.",
        "h1": 'Custom software and SaaS development <span>from MVP to scale.</span>',
        "lead": "We build web applications, internal tools and SaaS products, with logins, roles, dashboards, subscriptions and payments, and run them in production.",
        "service_type": "Custom software development",
        "intro": [
            "We build and run our own SaaS products, so we design for what matters after launch: reliable billing, clear dashboards, sensible permissions and costs that stay under control as usage grows.",
            "Whether you need an internal tool to replace spreadsheets or a SaaS product to sell to customers, we start with the smallest version that delivers value and grow it with real feedback.",
        ],
        "includes": [
            "SaaS products with sign-up, plans and subscriptions",
            "Web applications and customer portals",
            "Admin dashboards, reports and role-based access",
            "ERP, billing, inventory and bookkeeping tools",
            "Payment gateway integration and invoicing",
            "APIs and integrations with third-party services",
            "Cloud hosting, CI/CD and automated testing",
            "MVP development, then iteration after launch",
        ],
        "stack": ["React", "Next.js", "TypeScript", "Python", "FastAPI", "Django", "Firebase", "Google Cloud Run", "Vercel", "GitHub Actions"],
        "proof": ["quickhire", "khatakaro", "just1shop"],
        "faqs": [
            ("What is an MVP and do I need one?", "An MVP (minimum viable product) is the smallest version of your product that real users can use. Starting with one lets you launch sooner, learn from users and spend on the features that matter."),
            ("Can you build a SaaS with subscriptions and payments?", "Yes. We build plans, subscriptions, payment gateway integration and billing flows, the same way we run billing in our own products."),
            ("Do you work with existing codebases?", "Yes. We can take over, fix and extend an existing application after reviewing the code."),
            ("Where will my software be hosted?", "Usually on managed cloud platforms such as Google Cloud Run, Firebase or Vercel, set up under your own accounts so you stay in control."),
            ("Do you provide support after launch?", "Yes. We offer ongoing maintenance, monitoring and new features after launch."),
        ],
    },
]

# ------------------------------------------------------------- case studies --
CASES = {
    "just1shop": {
        "name": "Just1Shop",
        "meta": "QUICK COMMERCE · WEB + ANDROID",
        "url": "https://www.just1shop.com",
        "summary": "A quick-commerce grocery platform for fresh food and daily essentials with neighbourhood delivery.",
        "challenge": "A local grocery store needed customers to order online from a phone, pay digitally or on delivery, and track orders, while the owner managed stock and orders from one place.",
        "built": "A web store and Android app with categories, cart and checkout, UPI, card and cash-on-delivery payments, order tracking, and an owner dashboard with staff roles for handling orders.",
        "stack": "React, TypeScript, Vite, Capacitor (Android), Python backend, Firebase, Cashfree payments, automated browser and unit tests in CI",
    },
    "quickhire": {
        "name": "QuickHire AI",
        "meta": "AI RECRUITMENT · SAAS",
        "url": "https://www.thequickhire.in",
        "summary": "An AI recruitment platform that screens resumes and helps recruiters source and shortlist candidates faster.",
        "challenge": "Recruiters spend hours reading resumes that do not match the role, and small agencies cannot afford enterprise hiring tools.",
        "built": "A SaaS platform that scores resumes against a job from 0 to 100, exports shortlists to Excel and offers AI and X-Ray candidate search, with pay-per-use and subscription plans and regional pricing.",
        "stack": "React, Vite with server-side pre-rendering for SEO, Python API, LLM-based screening, Cashfree payments, Vercel and Render hosting",
    },
    "khatakaro": {
        "name": "KhataKaro",
        "meta": "AI BOOKKEEPING · KIRANA SHOPS",
        "url": "https://www.khatakaro.com",
        "summary": "A zero-entry digital khata (ledger), GST billing and stock app for small shops, usable on phone, computer or Telegram.",
        "challenge": "Small shop owners keep credit (udhaar), sales and stock in paper books, and typing every entry into an app takes too long.",
        "built": "A bookkeeping app with digital udhaar khata, GST billing and stock tracking, AI reading of bills from photos, Google and phone OTP login, a Telegram bot, and an Android app, with a Hindi and Hinglish interface.",
        "stack": "Next.js, TypeScript, Python backend on Google Cloud Run, Google Gemini for AI bill reading, Firebase Hosting, Telegram Bot API, Android (TWA)",
    },
    "automation": {
        "name": "Operations automation",
        "meta": "N8N + RAILWAY · PYTHON",
        "url": None,
        "summary": "Workflow automations that connect everyday tools and remove repetitive manual work.",
        "challenge": "Teams were checking several sites and apps by hand every day and copying information between them.",
        "built": "n8n workflows hosted on Railway that connect apps and services, and scheduled Python automations, such as a daily job search that sends matching results by Gmail and Telegram.",
        "stack": "n8n, Railway, Python, Gmail API, Telegram Bot API, scheduled jobs",
    },
}

PROCESS = [
    ("Discover", "We learn your goals, users and current process, then agree on scope, priorities and a timeline in writing."),
    ("Design & prototype", "We sketch the key screens and flows, and build a clickable or working prototype for early feedback."),
    ("Build & test", "We develop in short cycles with regular demos, and test on real devices before anything goes live."),
    ("Launch & support", "We deploy, connect your domain, set up Google Search Console and monitoring, and keep improving after launch."),
]


# ----------------------------------------------------------------- template --
def esc(text):
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def page(path, title, description, body, crumbs, extra_schema=()):
    """Render a full HTML page. path like 'services/website-development/'."""
    url = f"{SITE}/{path}"
    breadcrumb = {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": f"{SITE}/{href}"}
            for i, (name, href) in enumerate(crumbs)
        ],
    }
    webpage = {
        "@type": "WebPage",
        "@id": f"{url}#webpage",
        "url": url,
        "name": title,
        "description": description,
        "inLanguage": "en-IN",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "about": {"@id": ORG_ID},
        "breadcrumb": breadcrumb,
    }
    schema = {"@context": "https://schema.org", "@graph": [webpage, *extra_schema]}
    crumb_html = "".join(
        f'<li><a href="/{href}">{esc(name)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{esc(name)}</li>'
        for i, (name, href) in enumerate(crumbs)
    )
    html = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="theme-color" content="#061326" />
    <link rel="icon" type="image/png" sizes="512x512" href="/favicon.png" />
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(description)}" />
    <link rel="canonical" href="{url}" />
    <meta name="robots" content="index,follow,max-image-preview:large" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="{BRAND}" />
    <meta property="og:title" content="{esc(title)}" />
    <meta property="og:description" content="{esc(description)}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:image" content="{SITE}/og-image.png" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:locale" content="en_IN" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{esc(title)}" />
    <meta name="twitter:description" content="{esc(description)}" />
    <meta name="twitter:image" content="{SITE}/og-image.png" />
    <script type="application/ld+json">
{json.dumps(schema, indent=2, ensure_ascii=False)}
    </script>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="/styles.css" />
    <script src="/script.js" defer></script>
  </head>
  <body>
    <div class="site-shell">
{header()}
      <main id="top">
        <section class="page-hero">
          <div class="section-wrap">
            <nav aria-label="Breadcrumb"><ol class="breadcrumb">{crumb_html}</ol></nav>
{body}
      </main>
{footer()}
    </div>
  </body>
</html>
"""
    out = ROOT / path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8", newline="\n")
    return url


def header():
    return f"""      <header class="site-header">
        <a class="wordmark" href="/" aria-label="{LEGAL} home">
          <span class="mark" aria-hidden="true"><i></i><i></i><i></i></span>
          <span class="wordmark-copy"><span>TEJORA<span class="wordmark-ai"> AI TECHNOLOGIES</span></span><small>PIONEERING GENERAL, GENERATIVE &amp; AGENTIC INTELLIGENCE</small></span>
        </a>
        <button class="menu-toggle" type="button" aria-label="Open navigation" aria-expanded="false">
          <span></span><span></span>
        </button>
        <nav class="main-nav" aria-label="Main navigation">
          <a href="/services/">Services</a>
          <a href="/work/">Work</a>
          <a href="/about/">About</a>
          <a href="/#faq">FAQ</a>
        </nav>
        <a class="header-cta" href="/#contact">Start a project <span aria-hidden="true">↗</span></a>
      </header>"""


def footer():
    service_links = "\n".join(f'        <a href="/services/{s["slug"]}/">{esc(s["nav"])}</a>' for s in SERVICES)
    return f"""      <footer class="site-footer section-wrap">
        <a class="wordmark footer-wordmark" href="/">
          <span class="mark" aria-hidden="true"><i></i><i></i><i></i></span>
          <span>TEJORA<span class="wordmark-ai"> AI TECHNOLOGIES</span></span>
        </a>
        <span class="footer-tagline">Intelligence, in motion.</span>
        <div class="footer-links">
{service_links}
          <a href="/work/">Work</a>
          <a href="/about/">About</a>
          <a href="/pricing/">Pricing</a>
          <a href="/contact/">Contact</a>
          <a href="/terms/">Terms &amp; Conditions</a>
          <a href="/refunds/">Refunds &amp; Cancellations</a>
          <a href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">WhatsApp</a>
          <a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">LinkedIn</a>
        </div>
        <div class="company-details">
          <span class="copyright">© <span id="year"></span> {LEGAL} ({BRAND}). All rights reserved.</span>
        </div>
      </footer>"""


def cta(heading="Have a project in mind?", text="Tell us what you want to build. We reply with questions, ideas and next steps."):
    return f"""        <section class="cta-band">
          <div class="section-wrap">
            <div>
              <h2>{esc(heading)}</h2>
              <p>{esc(text)}</p>
            </div>
            <div class="page-actions">
              <a class="button button-dark" href="mailto:{EMAIL}?subject=New%20Project%20Inquiry">Email us <span aria-hidden="true">↗</span></a>
              <a class="button button-ghost" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">WhatsApp us <span aria-hidden="true">↗</span></a>
            </div>
          </div>
        </section>"""


def hero_end(h1, lead, primary=("Start a project", "/#contact")):
    return f"""            <h1>{h1}</h1>
            <p class="page-lead">{esc(lead)}</p>
            <div class="page-actions">
              <a class="button button-lime" href="{primary[1]}">{esc(primary[0])} <span aria-hidden="true">↗</span></a>
              <a class="button button-ghost" href="/work/">See our work <span aria-hidden="true">↗</span></a>
            </div>
          </div>
        </section>"""


def kicker(num, text):
    return f'<div class="section-kicker"><span>{num}</span> {esc(text)}</div>'


def steps_html():
    items = "\n".join(f"              <li><h3>{esc(t)}</h3><p>{esc(d)}</p></li>" for t, d in PROCESS)
    return f'            <ol class="steps">\n{items}\n            </ol>'


def faq_html(faqs):
    items = "\n".join(
        f"              <details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs
    )
    return f'            <div class="faq-list">\n{items}\n            </div>'


def case_card(key, num):
    c = CASES[key]
    return f"""              <a class="info-card" href="/work/#{key}"><span class="card-num">{num} · {esc(c['meta'])}</span><h3>{esc(c['name'])}</h3><p>{esc(c['summary'])}</p><span class="more">Read the case study ↗</span></a>"""


# -------------------------------------------------------------------- pages --
def build_service(s):
    path = f"services/{s['slug']}/"
    intro = "\n".join(f"            <p>{esc(p)}</p>" for p in s["intro"])
    includes = "\n".join(f"              <li>{esc(i)}</li>" for i in s["includes"])
    stack = "\n".join(f"              <li>{esc(t)}</li>" for t in s["stack"])
    proof = "\n".join(case_card(k, f"0{i + 1}") for i, k in enumerate(s["proof"]))
    others = "\n".join(
        f'              <a class="info-card" href="/services/{o["slug"]}/"><h3>{esc(o["nav"])}</h3><p>{esc(o["lead"])}</p><span class="more">Learn more ↗</span></a>'
        for o in SERVICES if o["slug"] != s["slug"]
    )
    body = f"""{hero_end(s['h1'], s['lead'])}
        <section class="page-section">
          <div class="section-wrap prose">
            {kicker('01', 'OVERVIEW')}
            <h2>Why work with {BRAND}</h2>
{intro}
          </div>
        </section>
        <section class="page-section">
          <div class="section-wrap">
            {kicker('02', 'WHAT WE DELIVER')}
            <h2>What's included</h2>
            <ul class="check-list">
{includes}
            </ul>
          </div>
        </section>
        <section class="page-section">
          <div class="section-wrap">
            {kicker('03', 'HOW WE WORK')}
            <h2>Our process</h2>
{steps_html()}
          </div>
        </section>
        <section class="page-section">
          <div class="section-wrap">
            {kicker('04', 'TECHNOLOGY')}
            <h2>Technologies we use</h2>
            <ul class="stack-list">
{stack}
            </ul>
          </div>
        </section>
        <section class="page-section">
          <div class="section-wrap">
            {kicker('05', 'PROOF')}
            <h2>Built and running in production</h2>
            <div class="card-grid">
{proof}
            </div>
          </div>
        </section>
        <section class="page-section">
          <div class="section-wrap">
            {kicker('06', 'FAQ')}
            <h2>Frequently asked questions</h2>
{faq_html(s['faqs'])}
          </div>
        </section>
{cta(f"Let's talk about your {s['nav'].lower()} project")}
        <section class="page-section">
          <div class="section-wrap">
            {kicker('07', 'MORE SERVICES')}
            <h2>Other services</h2>
            <div class="card-grid">
{others}
            </div>
          </div>
        </section>"""
    service_schema = {
        "@type": "Service",
        "@id": f"{SITE}/{path}#service",
        "name": s["nav"],
        "serviceType": s["service_type"],
        "description": s["description"],
        "provider": {"@id": ORG_ID},
        "areaServed": [{"@type": "Country", "name": "India"}, {"@type": "Place", "name": "Worldwide"}],
        "url": f"{SITE}/{path}",
    }
    return page(path, s["title"], s["description"], body,
                [("Home", ""), ("Services", "services/"), (s["nav"], path)], [service_schema])


def build_services_hub():
    cards = "\n".join(
        f'              <a class="info-card" href="/services/{s["slug"]}/"><span class="card-num">0{i + 1}</span><h3>{esc(s["nav"])}</h3><p>{esc(s["lead"])}</p><span class="more">Learn more ↗</span></a>'
        for i, s in enumerate(SERVICES)
    )
    body = f"""{hero_end('Software development services <span>for growing businesses.</span>',
                  'Websites, mobile apps, AI, automation and custom SaaS: designed, built and run by one focused team in India, for clients in India and worldwide.')}
        <section class="page-section">
          <div class="section-wrap">
            {kicker('01', 'SERVICES')}
            <h2>What we build</h2>
            <div class="card-grid">
{cards}
            </div>
          </div>
        </section>
        <section class="page-section">
          <div class="section-wrap">
            {kicker('02', 'HOW WE WORK')}
            <h2>One process, from idea to launch</h2>
{steps_html()}
          </div>
        </section>
{cta()}"""
    catalog = {
        "@type": "OfferCatalog",
        "name": f"{BRAND} services",
        "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["nav"], "url": f"{SITE}/services/{s['slug']}/"}}
            for s in SERVICES
        ],
    }
    return page("services/", "Development Services: Websites, Apps & AI | TejoraAI",
                "Website development, mobile apps, AI development, n8n workflow automation and custom SaaS software by TejoraAI (TEJORA AI TECHNOLOGIES), India.",
                body, [("Home", ""), ("Services", "services/")], [catalog])


def build_work():
    blocks = []
    for i, (key, c) in enumerate(CASES.items()):
        link = (f'<a class="case-link" href="{c["url"]}" target="_blank" rel="noopener">Visit {esc(c["name"])} ↗</a>'
                if c["url"] else '<a class="case-link" href="/services/workflow-automation/">Workflow automation service ↗</a>')
        blocks.append(f"""            <article class="case-study" id="{key}">
              <div>
                <span class="case-meta">0{i + 1} · {esc(c['meta'])}</span>
                <h2>{esc(c['name'])}</h2>
                <p>{esc(c['summary'])}</p>
                {link}
              </div>
              <div>
                <h3>The challenge</h3>
                <p>{esc(c['challenge'])}</p>
                <h3>What we built</h3>
                <p>{esc(c['built'])}</p>
                <h3>Technology</h3>
                <p>{esc(c['stack'])}</p>
              </div>
            </article>""")
    body = f"""{hero_end('Our work: <span>products we built and run.</span>',
                  'Live platforms for commerce, recruitment and small-business bookkeeping, plus automations that run every day. Each one was designed, built and launched by our team.')}
        <section class="page-section">
          <div class="section-wrap">
            {kicker('01', 'CASE STUDIES')}
{chr(10).join(blocks)}
          </div>
        </section>
{cta('Want something like this for your business?')}"""
    return page("work/", "Our Work: Case Studies in Apps, AI & SaaS | TejoraAI",
                "Case studies from TejoraAI: Just1Shop quick commerce, QuickHire AI recruitment, KhataKaro AI bookkeeping and n8n workflow automation.",
                body, [("Home", ""), ("Work", "work/")])


def build_about():
    body = f"""{hero_end('About TejoraAI: <span>a product-minded software studio.</span>',
                  f'{LEGAL} (TejoraAI) is an Indian software company that builds websites, apps, AI systems and automations, for our own products and for clients.')}
        <section class="page-section">
          <div class="section-wrap prose">
            {kicker('01', 'WHO WE ARE')}
            <h2>We build software we would use ourselves</h2>
            <p>TejoraAI runs its own products in production: Just1Shop for quick-commerce grocery delivery, QuickHire AI for recruitment and KhataKaro for small-shop bookkeeping. Building and operating them teaches us what clients need after launch: payments that work, pages that load fast on mobile, and systems that are easy to change.</p>
            <p>We bring the same approach to client projects. One focused team handles design, development, AI, hosting and launch, so you always know who is responsible.</p>
            <h3>What we believe</h3>
            <ul class="check-list">
              <li>Start small, launch early and improve with real feedback</li>
              <li>Use AI where it removes real work, not for show</li>
              <li>You own your code, domain and accounts</li>
              <li>Plain language, written estimates and regular demos</li>
            </ul>
          </div>
        </section>
        <section class="page-section">
          <div class="section-wrap">
            {kicker('02', 'HOW WE WORK')}
            <h2>Our process</h2>
{steps_html()}
          </div>
        </section>
{cta()}"""
    about = {"@type": "AboutPage", "@id": f"{SITE}/about/#about", "url": f"{SITE}/about/", "about": {"@id": ORG_ID}}
    return page("about/", "About TejoraAI | TEJORA AI TECHNOLOGIES, India",
                "About TejoraAI (TEJORA AI TECHNOLOGIES): an Indian software company building websites, apps, AI and automation for its own products and for clients.",
                body, [("Home", ""), ("About", "about/")], [about])


def policy(path, name, h1, lead, body, description):
    """A plain text page: pricing, contact, terms, refunds."""
    html = f"""{hero_end(h1, lead, ("Contact us", "/contact/"))}
        <section class="page-section">
          <div class="section-wrap prose">
{body}
          </div>
        </section>
{cta("Have a question?", "Email or WhatsApp us and we will help.")}"""
    return page(path, f"{name} | TejoraAI", description, html, [("Home", ""), (name, path)])


# KhataKaro's live plan prices. Keep in step with https://www.khatakaro.com (plan_service.py in that project).
KHATAKARO_PRICES = [
    ("Dukaan", "₹599 per year, or ₹99 for 28 days"),
    ("Dukaan Pro", "₹999 per year (launch offer, regular price ₹1,499), or ₹199 for 28 days"),
    ("Business", "₹2,999 per year, or ₹299 for 28 days"),
]


def build_pricing():
    plans = "\n".join(f"              <li><strong>{esc(n)}:</strong> {esc(v)}</li>" for n, v in KHATAKARO_PRICES)
    services = "\n".join(f'              <li><a href="/services/{x["slug"]}/">{esc(x["nav"])}</a></li>' for x in SERVICES)
    return policy("pricing/", "Pricing", "Pricing <span>in Indian rupees.</span>",
        "What our products cost, and how we price projects.",
        f"""            {kicker("01", "PRODUCTS")}
            <h2>KhataKaro plans</h2>
            <p>KhataKaro is our khata, billing and stock app for small shops. New shops start with a 30-day free trial. Plans are prepaid and do not renew automatically.</p>
            <ul class="check-list">
{plans}
            </ul>
            <p>See <a href="https://www.khatakaro.com" target="_blank" rel="noopener">khatakaro.com</a> for what each plan includes. <a href="https://www.thequickhire.in" target="_blank" rel="noopener">QuickHire AI</a> and <a href="https://www.just1shop.com" target="_blank" rel="noopener">Just1Shop</a> show their current prices on their own websites.</p>
            <h2>Project work</h2>
            <p>Every project is different, so we first agree on what you need and then send a written quote in Indian rupees (₹). Work starts only after you accept the quote. We quote for:</p>
            <ul class="check-list">
{services}
            </ul>""",
        "Prices in Indian rupees for KhataKaro plans, and how TejoraAI (TEJORA AI TECHNOLOGIES) quotes website, app, AI and automation projects.")


def build_contact():
    return policy("contact/", "Contact Us", "Contact <span>TejoraAI.</span>",
        "Questions about a project, a payment or one of our products? Write to us.",
        f"""            <h2>{LEGAL}</h2>
            <p><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
            <p><strong>WhatsApp:</strong> <a href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">+91 89877 67301</a></p>
            <h3>About a payment</h3>
            <p>Tell us the product name (KhataKaro, QuickHire AI or Just1Shop), the order id and the date of payment. Never send us your card number, UPI PIN, password or OTP.</p>""",
        "Contact TEJORA AI TECHNOLOGIES (TejoraAI) by email or WhatsApp about projects, payments and our products.")


def build_terms():
    return policy("terms/", "Terms & Conditions", "Terms <span>&amp; Conditions.</span>",
        f"These terms apply to this website and to project work done by {LEGAL}.",
        f"""            <h2>1. Who we are</h2>
            <p>{LEGAL} (“TejoraAI”, “we”) is an Indian software company. We build websites, apps, AI systems and automations for clients, and we run our own products: KhataKaro, QuickHire AI and Just1Shop.</p>
            <h2>2. Our products</h2>
            <p>Each product has its own website and terms, for example the <a href="https://www.khatakaro.com/terms" target="_blank" rel="noopener">KhataKaro terms</a>. When you use a product, that product's terms apply.</p>
            <h2>3. Quotes and project work</h2>
            <p>We send a written quote with the scope, price in Indian rupees and expected timeline. Work starts after you accept it. Changes to the scope may change the price or the timeline, and we agree on them in writing first.</p>
            <h2>4. Payments</h2>
            <p>Online payments are handled by payment providers such as Cashfree Payments. Card, UPI and bank details are entered on the provider's secure page; we do not see or store them. See <a href="/refunds/">Refunds &amp; Cancellations</a>.</p>
            <h2>5. Your content and code</h2>
            <p>You keep the rights to the material you give us. Once a project is fully paid, you receive its full source code. Open-source and third-party parts stay under their own licences.</p>
            <h2>6. Fair use</h2>
            <p>Please give us correct information, and do not ask us to build anything illegal or misuse this website.</p>
            <h2>7. Law</h2>
            <p>These terms follow the laws of India.</p>
            <h2>8. Contact</h2>
            <p>Questions? See <a href="/contact/">Contact Us</a>.</p>""",
        "Terms and conditions for the TejoraAI website and for project work by TEJORA AI TECHNOLOGIES.")


def build_refunds():
    return policy("refunds/", "Refunds & Cancellations", "Refunds <span>&amp; Cancellations.</span>",
        "How cancellations and refunds work for our projects and products.",
        f"""            <h2>1. Project work</h2>
            <p>You can cancel a project at any time by writing to us. If work has not started, your advance is refunded in full. If work has started, we charge only for the work done until then, share that work with you, and refund the rest.</p>
            <h2>2. Product plans</h2>
            <p>KhataKaro plans are prepaid, do not renew automatically, and are not refunded once active, except where the law requires it. There is a free trial, so you can check the app before you pay. QuickHire AI and Just1Shop follow the policies on their own websites.</p>
            <h2>3. Wrong or double payments</h2>
            <p>If you were charged by mistake or charged twice, write to us with the order id and date. We refund the extra amount in full.</p>
            <h2>4. How refunds are paid</h2>
            <p>Refunds go back to the same payment method. After we approve a refund it usually takes 5 to 7 working days to reach you, depending on your bank.</p>
            <h2>5. Contact</h2>
            <p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> or see <a href="/contact/">Contact Us</a>.</p>""",
        "Refund and cancellation policy of TEJORA AI TECHNOLOGIES (TejoraAI) for project work and product plans.")


def build_sitemap(urls):
    entries = "\n".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n  </url>" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}\n</urlset>\n',
        encoding="utf-8", newline="\n")


if __name__ == "__main__":
    urls = [f"{SITE}/", build_services_hub()]
    urls += [build_service(s) for s in SERVICES]
    urls += [build_work(), build_about(), build_pricing(), build_contact(), build_terms(), build_refunds()]
    build_sitemap(urls)
    print("\n".join(urls))
