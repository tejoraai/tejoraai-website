"""Build the inner pages of the TejoraAI website.

Run from the repository root:  python tools/build_pages.py

Writes services/, work/ and about/ pages plus sitemap.xml. Every page shares
the same head, header and footer, so edit the content below and run again.
The home page (index.html) is edited by hand.
"""
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://tejoraai.com"
BRAND = "TejoraAI"
SITE_NAME = "Tejora AI Technologies"  # name Google shows above results
LEGAL = "TEJORA AI TECHNOLOGIES"
EMAIL = "support@tejoraai.com"
WHATSAPP = "https://wa.me/918987767301?text=Hello%20TEJORA%20AI%20TECHNOLOGIES,%20I%20would%20like%20to%20discuss%20a%20project."
LINKEDIN = "https://www.linkedin.com/company/tejora-ai/"
KHATAKARO = "https://www.khatakaro.com"
TODAY = date.today().isoformat()
ORG_ID = f"{SITE}/#organization"

# ---------------------------------------------------------------- services --
SERVICES = [
    {
        "slug": "website-development",
        "nav": "Website development",
        "title": "Website Development Company in India | Tejora AI Technologies",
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
        "title": "Mobile App Development Company in India | Tejora AI Technologies",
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
        "title": "AI Development Company: AI Agents & LLM Apps | Tejora AI Technologies",
        "description": "TejoraAI builds practical AI: AI agents, LLM-powered apps, document and bill scanning, AI chatbots and Telegram bots that do real work for your business.",
        "h1": 'AI development and AI agents <span>that do real work.</span>',
        "lead": "We build practical AI features and AI agents: tools that read documents, screen information, answer questions and take actions inside your existing workflow.",
        "service_type": "Artificial intelligence development",
        "intro": [
            "Useful AI starts with a specific job, not a chatbot for its own sake. We find the repetitive, high-volume task in your business, such as reading bills, screening resumes or answering the same questions, and build an AI system that handles it reliably, with people kept in control.",
            "Our own products use AI in production: QuickHire AI scores and shortlists candidates, and KhataKaro reads handwritten slips and bills from photos, and takes voice entries, so shop owners do not type every entry by hand.",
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
        "title": "Workflow Automation & n8n Automation Services | Tejora AI Technologies",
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
        "title": "Custom Software & SaaS Development Company | Tejora AI Technologies",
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
        "meta": "DIGITAL KHATA & GST BILLING · OUR PRODUCT",
        "url": KHATAKARO,
        "summary": "A digital khata (udhaar ledger), GST billing and stock app for Indian shops, on Android, iPhone and computer through the web, in Hindi, Hinglish and English.",
        "challenge": "Kirana, medical, kapda, hardware and wholesale shop owners keep udhaar, sales and stock in paper diaries, chase payments by hand, and find most billing software too complex or too slow to use at the counter.",
        "built": "One app for the whole shop: udhaar khata with WhatsApp reminders carrying a UPI link, kaccha and GST bills printed on thermal or A4 printers or shared as PDF, stock with low-stock and expiry alerts, barcode scanning, a UPI QR on every bill, daily profit reports with Excel export, staff attendance and salary, offline mode with sync, PIN app lock and an audit trail, plus voice entry, AI reading of handwritten slips and a Telegram bot. It starts with one month free and no card.",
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



def organization():
    """Company details Google uses for the brand panel; same as index.html."""
    return {
        "@type": "Organization",
        "@id": ORG_ID,
        "name": LEGAL,
        "legalName": LEGAL,
        "alternateName": [SITE_NAME, BRAND, "Tejora AI"],
        "url": f"{SITE}/",
        "logo": f"{SITE}/assets/brand/tejora-logo-512.png",
        "image": f"{SITE}/og-image.jpg",
        "email": EMAIL,
        "telephone": PHONE,
        "identifier": {"@type": "PropertyValue", "propertyID": "Udyam Registration Number", "value": UDYAM},
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Main Road, Bhurkunda Bazar",
            "addressLocality": "Bhurkunda, Patratu",
            "addressRegion": "Jharkhand",
            "postalCode": "829106",
            "addressCountry": "IN",
        },
        "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "email": EMAIL,
                         "telephone": PHONE, "areaServed": "IN", "availableLanguage": ["en", "hi"]},
        "brand": [
            {"@type": "Brand", "name": "KhataKaro", "url": "https://www.khatakaro.com/"},
            {"@type": "Brand", "name": "QuickHire AI", "url": "https://www.thequickhire.in/"},
            {"@type": "Brand", "name": "Just1Shop", "url": "https://www.just1shop.com/"},
        ],
        "sameAs": [LINKEDIN],
        "areaServed": "IN",
    }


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
    schema = {"@context": "https://schema.org", "@graph": [webpage, organization(), *extra_schema]}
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
    <link rel="icon" href="/favicon.ico" sizes="48x48" />
    <link rel="icon" type="image/png" sizes="512x512" href="/favicon.png" />
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(description)}" />
    <link rel="canonical" href="{url}" />
    <meta name="robots" content="index,follow,max-image-preview:large" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="{SITE_NAME}" />
    <meta property="og:title" content="{esc(title)}" />
    <meta property="og:description" content="{esc(description)}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:image" content="{SITE}/og-image.jpg" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:locale" content="en_IN" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{esc(title)}" />
    <meta name="twitter:description" content="{esc(description)}" />
    <meta name="twitter:image" content="{SITE}/og-image.jpg" />
    <script type="application/ld+json">
{json.dumps(schema, indent=2, ensure_ascii=False)}
    </script>
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-V51G4NZXFJ"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag("js", new Date());
      gtag("config", "G-V51G4NZXFJ", {{ anonymize_ip: true }});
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
          <img class="brand-emblem" src="/assets/brand/tejora-emblem-simple.svg" alt="" width="44" height="44" />
          <span class="wordmark-copy"><span>TEJORA<span class="wordmark-ai"> AI TECHNOLOGIES</span></span><small>PIONEERING GENERAL, GENERATIVE &amp; AGENTIC INTELLIGENCE</small></span>
        </a>
        <button class="menu-toggle" type="button" aria-label="Open navigation" aria-expanded="false">
          <span></span><span></span>
        </button>
        <nav class="main-nav" aria-label="Main navigation">
          <a href="/services/">Services</a>
          <a href="/products/">Products</a>
          <a href="/work/">Work</a>
          <a href="/about/">About</a>
          <a href="/contact/">Contact</a>
        </nav>
        <a class="header-cta" href="/#contact">Start a project <span aria-hidden="true">↗</span></a>
      </header>"""


def footer():
    service_links = "\n".join(f'        <a href="/services/{s["slug"]}/">{esc(s["nav"])}</a>' for s in SERVICES)
    return f"""      <footer class="site-footer section-wrap">
        <div class="footer-banner">
          <a class="fb-emblem" href="/" aria-label="TEJORA AI TECHNOLOGIES home"><i class="fb-ring" aria-hidden="true"></i><img src="/assets/brand/tejora-emblem.svg" alt="" width="96" height="96" loading="lazy" /></a>
          <div class="fb-copy">
            <p class="fb-title">Websites &amp; apps that <span>work smarter.</span></p>
            <ul class="fb-chips" aria-label="What we build"><li>Websites</li><li>Web &amp; mobile apps</li><li>AI solutions</li><li>Automation</li></ul>
          </div>
          <div class="fb-social">
            <span class="fb-label">Follow &amp; connect</span>
            <div class="fb-icons">
              <a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer" aria-label="TejoraAI on LinkedIn" title="LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.06c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1V21h-4v-5.1c0-1.22-.02-2.79-1.7-2.79-1.7 0-1.96 1.33-1.96 2.7V21h-4z"/></svg></a>
              <a href="{WHATSAPP}" target="_blank" rel="noopener noreferrer" aria-label="Chat on WhatsApp" title="WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.04 2a9.9 9.9 0 0 0-8.5 14.98L2 22l5.17-1.5A9.9 9.9 0 1 0 12.04 2zm0 18.1a8.2 8.2 0 0 1-4.2-1.15l-.3-.18-3.07.9.92-3-.2-.31a8.2 8.2 0 1 1 6.85 3.74zm4.5-6.14c-.25-.12-1.46-.72-1.69-.8-.22-.09-.39-.13-.55.12-.16.25-.63.8-.78.96-.14.17-.29.19-.53.06a6.7 6.7 0 0 1-3.34-2.92c-.25-.43.25-.4.72-1.33.08-.16.04-.3-.02-.43-.06-.12-.55-1.33-.76-1.82-.2-.48-.4-.41-.55-.42h-.47a.9.9 0 0 0-.65.3c-.22.25-.86.84-.86 2.04s.88 2.37 1 2.53c.13.17 1.73 2.64 4.2 3.7 1.56.68 2.17.74 2.95.62.48-.07 1.46-.6 1.67-1.18.2-.58.2-1.07.14-1.18-.06-.1-.22-.16-.47-.29z"/></svg></a>
              <a href="mailto:{EMAIL}" aria-label="Email {EMAIL}" title="Email"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2.3V17h16V7.3l-8 5.2zM5.3 7l6.7 4.3L18.7 7z"/></svg></a>
              <a href="{PHONE_HREF}" aria-label="Call +91 89877 67301" title="Call"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.46.57 3.6a1 1 0 0 1-.25 1z"/></svg></a>
            </div>
          </div>
          <svg class="fb-trace" viewBox="0 0 1200 24" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="fbTrace" x1="0" x2="1"><stop offset="0" stop-color="#32E7FF" stop-opacity="0"/><stop offset=".25" stop-color="#32E7FF"/><stop offset=".75" stop-color="#3F8CFF"/><stop offset="1" stop-color="#7C5CFF" stop-opacity=".2"/></linearGradient></defs><path d="M0 20H860L876 4H1200" fill="none" stroke="url(#fbTrace)" stroke-width="1.5" vector-effect="non-scaling-stroke"/></svg>
        </div>
        <a class="wordmark footer-wordmark" href="/">
          <img class="brand-emblem brand-emblem-sm" src="/assets/brand/tejora-emblem-simple.svg" alt="" width="34" height="34" />
          <span>TEJORA<span class="wordmark-ai"> AI TECHNOLOGIES</span></span>
        </a>
        <span class="footer-tagline">Intelligence, in motion.</span>
        <div class="footer-links">
{service_links}
          <a href="/work/">Work</a>
          <a href="/about/">About</a>
          <a href="/products/">Products &amp; pricing</a>
          <a href="{KHATAKARO}" target="_blank" rel="noopener">KhataKaro</a>
          <a href="/contact/">Contact</a>
          <a href="/terms/">Terms</a>
          <a href="/refund-policy/">Refunds &amp; cancellations</a>
          <a href="/privacy/">Privacy</a>
          <a href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">WhatsApp</a>
          <a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">LinkedIn</a>
        </div>
        <div class="company-details">
          <span class="copyright">© <span id="year"></span> {LEGAL} ({BRAND}). All rights reserved.</span>
          <span class="copyright">{ADDRESS} · <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{PHONE_HREF}">{PHONE}</a></span>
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
    return page("services/", "Development Services: Websites, Apps & AI | Tejora AI Technologies",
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
    return page("work/", "Our Work: Case Studies in Apps, AI & SaaS | Tejora AI Technologies",
                "Case studies from TejoraAI: Just1Shop quick commerce, QuickHire AI recruitment, KhataKaro khata and GST billing and n8n workflow automation.",
                body, [("Home", ""), ("Work", "work/")])


def build_about():
    body = f"""{hero_end('About TejoraAI: <span>a product-minded software studio.</span>',
                  f'{LEGAL} (TejoraAI) is an Indian software company that builds websites, apps, AI systems and automations, for our own products and for clients.')}
        <section class="page-section">
          <div class="section-wrap prose">
            {kicker('01', 'WHO WE ARE')}
            <h2>We build software we would use ourselves</h2>
            <p>TejoraAI runs its own products in production: Just1Shop for quick-commerce grocery delivery, QuickHire AI for recruitment and KhataKaro, our digital khata and GST billing app for shops. Building and operating them teaches us what clients need after launch: payments that work, pages that load fast on mobile, and systems that are easy to change.</p>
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
    return page("about/", "About TEJORA AI TECHNOLOGIES (TejoraAI), India",
                "About TejoraAI (TEJORA AI TECHNOLOGIES): an Indian software company building websites, apps, AI and automation for its own products and for clients.",
                body, [("Home", ""), ("About", "about/")], [about])



# ------------------------------------------------- products, contact, policies --
ADDRESS = "Main Road, Bhurkunda Bazar, Bhurkunda, Patratu, Ramgarh, Jharkhand 829106, India"
UDYAM = "UDYAM-JH-19-0025441"
PHONE = "+91 89877 67301"
PHONE_HREF = "tel:+918987767301"
POLICY_DATE = "24 December 2026"

# Prices in INR, kept in step with each product's own pricing page.
PRODUCTS = [
    {
        "key": "khatakaro",
        "name": "KhataKaro",
        "meta": "BOOKKEEPING · KIRANA & SMALL SHOPS",
        "url": "https://www.khatakaro.com",
        "summary": "Digital udhaar khata, GST billing, stock and staff salary app for Indian shops, in Hindi, Hinglish and English. Works offline, on phone and computer.",
        "plans": [
            ("Free trial", "₹0", "1 month, every feature, no card needed"),
            ("Chota Dukaan", "₹99", "per 28 days"),
            ("Chota Dukaan Pro", "₹199", "per 28 days"),
            ("Chota Business", "₹299", "per 28 days"),
            ("Dukaan", "₹599", "per year"),
            ("Dukaan Pro", "₹999", "per year (launch offer, regular ₹1,499)"),
            ("Business", "₹2,999", "per year"),
        ],
        "policies": ("https://www.khatakaro.com/terms", "https://www.khatakaro.com/refund-policy"),
    },
    {
        "key": "quickhire",
        "name": "QuickHire AI",
        "meta": "AI RECRUITMENT · SAAS",
        "url": "https://www.thequickhire.in",
        "summary": "AI resume screening that scores up to 20 resumes against a job from 0 to 100, with candidate sourcing and Excel shortlists for recruiters.",
        "plans": [
            ("Free", "₹0", "5 free screenings on signup"),
            ("Pay per use", "₹49", "per screening, credits never expire"),
            ("Monthly", "₹1,999", "per month"),
            ("Annual", "₹19,999", "per year"),
        ],
        "policies": ("https://www.thequickhire.in/terms", "https://www.thequickhire.in/refund-policy"),
    },
]


def legal_page(path, title, description, h1, lead, sections, crumb):
    """A plain policy page: hero, then prose sections of (heading, html)."""
    blocks = "\n".join(f"            <h2>{esc(h)}</h2>\n            {html}" for h, html in sections)
    body = f"""            <h1>{h1}</h1>
            <p class="page-lead">{esc(lead)}</p>
          </div>
        </section>
        <section class="page-section">
          <div class="section-wrap prose legal">
{blocks}
          </div>
        </section>
{cta('Questions about this page?', f'Write to {EMAIL} or call {PHONE}.')}"""
    return page(path, title, description, body, [("Home", ""), (crumb, path)])


def company_block():
    return (f"<p><strong>{LEGAL}</strong> (TejoraAI)<br />{esc(ADDRESS)}<br />"
            f"Udyam Reg. No. {UDYAM}<br />Email: <a href=\"mailto:{EMAIL}\">{EMAIL}</a><br />"
            f"Phone: <a href=\"{PHONE_HREF}\">{PHONE}</a></p>")


KHATAKARO_FEATURES = [
    ("Udhaar khata", "Every customer's balance and history, one tap away."),
    ("GST & kaccha bills", "Print on thermal or A4 printers, or share as PDF."),
    ("WhatsApp reminders", "Payment reminders with a UPI link, so dues come back."),
    ("Stock & alerts", "Stock updates on every bill, with low-stock and expiry alerts."),
    ("Daily profit", "Sales, expenses and reports, with Excel export."),
    ("Barcode scan", "Scan with the phone camera straight into the bill."),
    ("UPI QR on every bill", "Customers pay with GPay, PhonePe or Paytm."),
    ("Staff & salary", "Attendance and salary worked out for you."),
    ("Works offline", "Keep billing without internet; it syncs when back online."),
    ("App lock & audit trail", "PIN lock and a record of every entry."),
]
KHATAKARO_SOCIAL = [
    ("YouTube", "https://www.youtube.com/@khatakaroapp"),
    ("Instagram", "https://www.instagram.com/khatakaroai/"),
    ("Telegram bot", "https://t.me/KhataKaroBot"),
]


def khatakaro_app_schema():
    return {
        "@type": "SoftwareApplication",
        "@id": f"{KHATAKARO}/#app",
        "name": "KhataKaro",
        "alternateName": ["Khata Karo", "KhataKaro khata app"],
        "url": KHATAKARO,
        "applicationCategory": "BusinessApplication",
        "operatingSystem": "Android, Web",
        "inLanguage": ["hi", "en-IN"],
        "description": "Digital khata (udhaar ledger), GST billing, stock and UPI payment app for Indian shops.",
        "creator": {"@id": ORG_ID},
        "publisher": {"@id": ORG_ID},
        "sameAs": [u for _, u in KHATAKARO_SOCIAL],
    }


def khatakaro_spotlight():
    features = "\n".join(
        f'              <li><h3>{esc(t)}</h3><p>{esc(d)}</p></li>' for t, d in KHATAKARO_FEATURES)
    social = " · ".join(
        f'<a class="inline-link" href="{u}" target="_blank" rel="noopener">{esc(n)}</a>' for n, u in KHATAKARO_SOCIAL)
    return f"""        <section class="page-section" id="khatakaro-features">
          <div class="section-wrap">
            {kicker('01', 'FLAGSHIP PRODUCT')}
            <div class="spotlight">
              <div class="spotlight-copy">
                <span class="spotlight-badge">1 month free · No card · No setup</span>
                <h2>KhataKaro: <span>the whole shop's accounts, on your phone.</span></h2>
                <p lang="hi" class="spotlight-hi">दुकान का पूरा हिसाब, अब आपके फ़ोन में।</p>
                <p>KhataKaro replaces the udhaar diary with one simple app for khata, GST billing, stock and payments. It works on Android, iPhone and computer through the web, in Hindi, Hinglish and English.</p>
                <p class="spotlight-meta">For kirana, medical, kapda, hardware and wholesale shops</p>
                <div class="page-actions">
                  <a class="button button-lime" href="{KHATAKARO}" target="_blank" rel="noopener">Try KhataKaro free <span aria-hidden="true">↗</span></a>
                  <a class="button button-ghost" href="#khatakaro">See KhataKaro prices <span aria-hidden="true">↓</span></a>
                </div>
                <p class="spotlight-meta">Follow KhataKaro: {social}</p>
              </div>
              <ul class="feature-grid">
{features}
              </ul>
            </div>
          </div>
        </section>"""


def build_products():
    cards = []
    for i, p in enumerate(PRODUCTS):
        rows = "\n".join(
            f"                  <tr><td>{esc(n)}</td><td class=\"price\">{esc(pr)}</td><td>{esc(note)}</td></tr>"
            for n, pr, note in p["plans"])
        terms, refund = p["policies"]
        cards.append(f"""            <article class="case-study" id="{p['key']}">
              <div>
                <span class="case-meta">0{i + 1} · {esc(p['meta'])}</span>
                <h2>{esc(p['name'])}</h2>
                <p>{esc(p['summary'])}</p>
                <a class="case-link" href="{p['url']}" target="_blank" rel="noopener">Visit {esc(p['name'])} ↗</a>
              </div>
              <div>
                <h3>Plans and prices (INR)</h3>
                <table class="price-table">
                  <thead><tr><th>Plan</th><th>Price</th><th>Billing</th></tr></thead>
                  <tbody>
{rows}
                  </tbody>
                </table>
                <p class="small-note">Bought and used online; nothing is shipped. <a href="{terms}" target="_blank" rel="noopener">Terms</a> · <a href="{refund}" target="_blank" rel="noopener">Refund policy</a></p>
              </div>
            </article>""")
    services = "\n".join(
        f'              <li><a href="/services/{s["slug"]}/">{esc(s["nav"])}</a></li>' for s in SERVICES)
    body = f"""{hero_end('Products and pricing: <span>clear prices in Indian rupees.</span>',
                  f'{LEGAL} builds and runs its own software products. All prices are in INR and paid online in advance. Custom projects are priced by a written quote before any work starts.',
                  ('Contact us', '/contact/'))}
{khatakaro_spotlight()}
        <section class="page-section">
          <div class="section-wrap">
            {kicker('02', 'PLANS AND PRICES')}
{chr(10).join(cards)}
          </div>
        </section>
        <section class="page-section">
          <div class="section-wrap prose">
            {kicker('03', 'CUSTOM SERVICES')}
            <h2>Custom software for your business</h2>
            <p>We also build websites, mobile apps, AI features, automations and SaaS products for clients. Every project gets a written quote in INR with the scope, timeline and payment schedule, and work starts only after you accept it.</p>
            <ul class="check-list">
{services}
            </ul>
          </div>
        </section>
{cta()}"""
    offers = []
    for p in PRODUCTS:
        for n, pr, note in p["plans"]:
            offers.append({"@type": "Offer", "name": f"{p['name']} {n}", "price": pr.replace("₹", "").replace(",", ""),
                           "priceCurrency": "INR", "description": note, "url": p["url"]})
    catalog = {"@type": "OfferCatalog", "@id": f"{SITE}/products/#catalog", "name": f"{BRAND} products and pricing",
               "itemListElement": offers}
    return page("products/", "Products & Pricing in INR | KhataKaro, QuickHire AI | Tejora AI Technologies",
                "Products and prices from TEJORA AI TECHNOLOGIES: KhataKaro khata and billing app from ₹99, QuickHire AI resume screening from ₹49. Prices in INR.",
                body, [("Home", ""), ("Products", "products/")], [catalog, khatakaro_app_schema()])


def build_contact():
    sections = [
        ("Email", f'<p><a href="mailto:{EMAIL}">{EMAIL}</a><br />We reply within 7 days.</p>'),
        ("Phone and WhatsApp", f'<p><a href="{PHONE_HREF}">{PHONE}</a><br /><a href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">Message us on WhatsApp</a></p>'),
        ("Address", company_block()),
        ("Product support", '<p>For help with a product, you can also use its own support page: <a href="https://www.khatakaro.com/contact" target="_blank" rel="noopener">KhataKaro</a> or <a href="https://www.thequickhire.in" target="_blank" rel="noopener">QuickHire AI</a>.</p>'),
        ("Payments", '<p>For a payment problem, write the date, amount and payment reference. We never ask for your card number, UPI PIN, OTP or password. See the <a href="/refund-policy/">refund and cancellation policy</a>.</p>'),
    ]
    contact = {"@type": "ContactPage", "@id": f"{SITE}/contact/#contact", "url": f"{SITE}/contact/", "about": {"@id": ORG_ID}}
    url = legal_page("contact/", "Contact Us | TEJORA AI TECHNOLOGIES (TejoraAI)",
                     f"Contact TEJORA AI TECHNOLOGIES: email {EMAIL}, phone {PHONE}, address in Ramgarh, Jharkhand, India.",
                     'Contact <span>TEJORA AI TECHNOLOGIES.</span>',
                     "Questions about a project, a product or a payment? Here is how to reach us.",
                     sections, "Contact")
    return url


def build_terms():
    sections = [
        ("Who we are", f"<p>This website (tejoraai.com) is run by {LEGAL} (TejoraAI), a registered MSME in India. By using this website or buying from us you agree to these terms.</p>{company_block()}"),
        ("Our products and services", '<p>We sell online software subscriptions for our own products, listed with their prices on the <a href="/products/">products and pricing</a> page, and custom software services (websites, apps, AI and automation) priced by a written quote. Each product also has its own terms of use on its website, which apply when you use that product.</p>'),
        ("Prices and payment", "<p>All prices are in Indian rupees (INR). Subscriptions are paid online in advance through our payment partner Cashfree Payments, using UPI, cards, net banking or wallets. Taxes, where they apply, are shown before you pay. For custom services, the payment schedule is set out in the quote you accept.</p>"),
        ("Delivery", "<p>Everything we sell is digital. A subscription starts in your account as soon as the payment is confirmed. Custom work is delivered as agreed in the quote, as source code, a live website or app, or access to the system we built. Nothing is shipped by post.</p>"),
        ("Cancellations and refunds", '<p>See our <a href="/refund-policy/">refund and cancellation policy</a>.</p>'),
        ("Your responsibilities", "<p>Give correct details when you buy, keep your login safe, and use our products lawfully. Do not try to break, copy or resell our software without written permission.</p>"),
        ("Ownership", "<p>Our products, brand and website content belong to TEJORA AI TECHNOLOGIES. For custom projects, you own the code and content we build for you once it has been paid for, unless the quote says otherwise.</p>"),
        ("Liability", "<p>We work hard to keep our products and services running and correct, but they are provided as they are. To the extent the law allows, our total liability for any claim is limited to the amount you paid us for the product or service in question in the 12 months before the claim.</p>"),
        ("Changes", f"<p>We may update these terms. The date below shows the latest version. Last updated: {POLICY_DATE}.</p>"),
        ("Law and disputes", "<p>These terms are governed by the laws of India. Courts in Ramgarh, Jharkhand have jurisdiction. Please write to us first; most problems can be solved quickly.</p>"),
    ]
    return legal_page("terms/", "Terms & Conditions | TEJORA AI TECHNOLOGIES",
                      "Terms and conditions for buying products and services from TEJORA AI TECHNOLOGIES (TejoraAI): prices in INR, online payment, digital delivery and disputes.",
                      'Terms <span>&amp; conditions.</span>',
                      f"The rules for using this website and buying products or services from {LEGAL}.",
                      sections, "Terms & Conditions")


def build_refund():
    sections = [
        ("Subscriptions (KhataKaro, QuickHire AI)", "<ul class=\"plain-list\"><li>Try first: each product has a free trial or free plan, so you can check it suits you before paying.</li><li>Plans are prepaid for their period. You can stop at any time; a paid plan keeps working until its last day.</li><li>Payments for a plan that has started are not refunded, except where the law requires it or as below.</li><li>If you were charged twice, charged the wrong amount, or paid and the plan did not start, write to us and we will refund the extra or failed payment in full.</li></ul>"),
        ("Custom services", "<ul class=\"plain-list\"><li>You can cancel a project in writing at any time.</li><li>Any advance for work not yet started is refunded. Work already done and delivered up to the cancellation is charged as per the quote.</li><li>The quote you accept may set out milestone payments; those terms apply to that project.</li></ul>"),
        ("How to ask for a refund", f'<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="{PHONE_HREF}">{PHONE}</a> with the product, date, amount and payment reference. Never share your card number, UPI PIN, OTP or password.</p>'),
        ("When you get the money", "<p>An approved refund is made to the original payment method through Cashfree Payments. Banks usually take 5 to 7 working days to show it in your account.</p>"),
        ("Delivery", "<p>Our products are online services, so nothing is shipped. A subscription starts in your account as soon as the payment is confirmed.</p>"),
        ("Contact", company_block()),
    ]
    return legal_page("refund-policy/", "Refund & Cancellation Policy | TEJORA AI TECHNOLOGIES",
                      "Refund and cancellation policy of TEJORA AI TECHNOLOGIES (TejoraAI): prepaid subscriptions, double charges refunded in full, custom project cancellations and refund timelines.",
                      'Refund &amp; <span>cancellation policy.</span>',
                      f"How cancellations and refunds work for products and services bought from {LEGAL}. Last updated: {POLICY_DATE}.",
                      sections, "Refund & Cancellation")


def build_privacy():
    sections = [
        ("This website", "<p>tejoraai.com uses Google Analytics to count visits and see which pages and links people use (for example clicks on email, phone or WhatsApp). Google Analytics sets cookies and receives your IP address, browser and device details. We use these reports only to improve this website, not for advertising, and we do not use advertising trackers. You can block it in your browser’s cookie settings or with Google’s opt-out add-on (tools.google.com/dlpage/gaoptout). The contact form does not send anything to our servers: it opens a pre-filled email in your own email app, which you choose to send. The page loads fonts from Google Fonts and some images from Unsplash, which receive your browser's IP address when they send those files.</p>"),
        ("Emails and calls", "<p>When you email, call or message us, we keep your name, contact details and what you wrote, only to reply and to provide the service you asked for. We do not sell or share it for marketing.</p>"),
        ("Payments", "<p>Payments are handled by Cashfree Payments. We never see or store your card number, UPI PIN or bank password.</p>"),
        ("Our products", '<p>Each product has its own privacy policy for the data you keep in it, for example the <a href="https://www.khatakaro.com/privacy" target="_blank" rel="noopener">KhataKaro privacy policy</a>.</p>'),
        ("Your choices", f'<p>Ask us at any time to see, correct or delete what we hold about you: write to <a href="mailto:{EMAIL}">{EMAIL}</a>. Grievance Officer: Suraj Gupta.</p>'),
        ("Contact", company_block()),
    ]
    return legal_page("privacy/", "Privacy Policy | TEJORA AI TECHNOLOGIES",
                      "Privacy policy of TEJORA AI TECHNOLOGIES (TejoraAI): Google Analytics on this website, what we keep when you contact us, and payments through Cashfree.",
                      'Privacy <span>policy.</span>',
                      f"What {LEGAL} does with your information. Last updated: {POLICY_DATE}.",
                      sections, "Privacy Policy")


def build_sitemap(urls):
    entries = "\n".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n  </url>" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}\n</urlset>\n',
        encoding="utf-8", newline="\n")


if __name__ == "__main__":
    urls = [f"{SITE}/", build_services_hub()]
    urls += [build_service(s) for s in SERVICES]
    urls += [build_work(), build_about(), build_products(), build_contact(), build_terms(), build_refund(), build_privacy()]
    build_sitemap(urls)
    print("\n".join(urls))
