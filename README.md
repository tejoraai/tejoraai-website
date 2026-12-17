# TEJORA AI TECHNOLOGIES website

A responsive, dependency-free static company website. It can be hosted without a paid server or build process.

## Preview locally

Open `index.html` in a browser, or run a local static server from this folder:

```powershell
python -m http.server 8000
```

Then visit http://localhost:8000.

## Hosting (GitHub Pages) and the GoDaddy domain

The site is served free by GitHub Pages from this repository (`skynextai.github.io`). The `CNAME` file sets the custom domain to `tejoraai.thequickhire.in`.

1. Push to `main`. In GitHub, open the repository's **Settings** > **Pages** and check that **Custom domain** shows `tejoraai.thequickhire.in`. Enter it and save if it does not.
2. In GoDaddy, open **thequickhire.in** > **DNS** > **Add new record**:

	| Type | Name | Value | TTL |
	| --- | --- | --- | --- |
	| `CNAME` | `tejoraai` | `skynextai.github.io` | 1 hour |

	Do not change the `@` or `www` records for `thequickhire.in`, which serve QuickHire AI.
3. Once DNS has propagated (usually minutes, up to 48 hours), tick **Enforce HTTPS** under **Settings** > **Pages**.
4. A GitHub Pages site has one custom domain, so `skynextai.thequickhire.in` stops serving this site. You can delete its `skynextai` CNAME in GoDaddy when you no longer need it.

The `thequickhire.in` domain renewal is still paid to GoDaddy.

## Before publishing

- The contact and footer links use `https://tejoraai.thequickhire.in`.
- `robots.txt` and `sitemap.xml` point search crawlers to the canonical homepage. This is currently a single-page site, so section links such as `#contact` are not separate pages in Google's index.
- After publishing, verify the domain in Google Search Console, submit `https://tejoraai.thequickhire.in/sitemap.xml`, and use URL Inspection to request a crawl. Crawling and inclusion in search results are controlled by Google and are not immediate or guaranteed.
- Replace the external circuit-board photo URL in `index.html` with a company-owned image if you have one. The current photo is served by Unsplash and needs an internet connection.
- Add a real project email or inquiry form destination once you choose where project requests should go.
- Address, phone and Udyam number are intentionally not shown; they are not required for Google indexing or for this services site.
