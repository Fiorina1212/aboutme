# Yuhan Chen · Academic Homepage

Live site: https://fiorina1212.github.io/aboutme/

A responsive, dependency-free academic homepage for Yuhan Chen. Includes all 15 publications from the supplied CV, research experience, education, publication filters, a persistent light/dark theme. Text and publications remain accessible without JavaScript.

## Update content

- Edit `publications.json` for titles, authors, venues, descriptions, and verified paper/code links. `selected` controls the Selected filter.
- Edit `scripts/build.py` for the biography, research interests, experience, education, updates, and profile links.
- Run `python3 scripts/build.py` to regenerate `index.html`, then commit and push the generated file.
- Edit `styles.css` for visual changes. The profile photo is stored in `assets/portrait.jpg`.

## GitHub Pages

Repository **Settings → Pages → Build and deployment**:

1. Source: **Deploy from a branch**.
2. Branch: **main**, folder: **/ (root)**.
3. Save. GitHub publishes at the live-site URL above.

No Node.js, package installation, or custom Actions workflow is needed. The `.nojekyll` file serves the static files directly. Use relative asset paths so the `/aboutme/` project-site prefix works.

## Content sources

Professional information and publication status follow the owner’s supplied CV. Paper links were checked against arXiv, ACL Anthology, and publisher/author repositories where available. Google Scholar profile: https://scholar.google.com/citations?user=FnFS63IAAAAJ&hl=en. Semantic Scholar profile: https://www.semanticscholar.org/author/Yuhan-Chen/2266420263.

