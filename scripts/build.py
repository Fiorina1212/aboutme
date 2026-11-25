"""Build a dependency-free academic homepage from publications.json."""
import html
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
esc = html.escape
papers = json.loads((ROOT / 'publications.json').read_text())

def paper(p):
    authors = esc(p['authors']).replace('Yuhan Chen*', '<strong>Yuhan Chen*</strong>').replace('Yuhan Chen,', '<strong>Yuhan Chen</strong>,')
    if p.get('contribution'):
        authors = authors.replace('<strong>Yuhan Chen</strong>', '<strong>Yuhan Chen</strong><sup><a href="#gsar-contribution" aria-label="Yuhan Chen contribution note">†</a></sup>', 1)
    title = esc(p['title'])
    if p.get('url'):
        title = f'<a href="{esc(p["url"])}">{title}</a>'
    links = f'<a href="{esc(p["url"])}">Paper</a>' if p.get('url') else ''
    if p.get('code'):
        links += f'<a href="{esc(p["code"])}">Code</a>'
    desc = f'<p class="paper-description">{esc(p["description"])}</p>' if p.get('description') else ''
    note = f'<p class="paper-note">{esc(p["note"])}</p>' if p.get('note') else ''
    if p.get('contribution'):
        note = f'<p class="paper-note" id="gsar-contribution"><span aria-hidden="true">†</span> {esc(p["contribution"])}</p>'
    article_id = f' id="{esc(p["id"])}"' if p.get('id') else ''
    return f'''<article{article_id} class="paper" data-selected="{str(p.get('selected', False)).lower()}" data-year="{p['year']}">
      <div class="paper-meta"><span class="venue">{esc(p['venue'])}</span>{'<span class="distinction">SAC Highlights</span>' if p.get('highlight') else ''}</div>
      <h3>{title}</h3><p class="authors">{authors}</p>{desc}{note}
      <div class="paper-links">{links}</div></article>'''

pubs = '\n'.join(paper(p) for p in sorted(papers, key=lambda p: p['year'], reverse=True))
page = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Yuhan Chen | Agentic RL &amp; Large Language Models</title>
<meta name="description" content="Yuhan Chen, Research Assistant at NTU. Research in agentic reinforcement learning, large language models, multimodal agents, and long-context modeling.">
<meta name="color-scheme" content="light dark"><meta property="og:title" content="Yuhan Chen | Research">
<meta property="og:description" content="Agentic reinforcement learning, large language models, and scalable AI training systems."><meta property="og:type" content="website"><meta property="og:url" content="https://fiorina1212.github.io/aboutme/">
<link rel="canonical" href="https://fiorina1212.github.io/aboutme/"><link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
<link rel="stylesheet" href="styles.css?v=STYLES_VERSION"><script src="theme.js"></script><script src="main.js?v=SCRIPT_VERSION" defer></script>
</head><body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="nav-wrap"><a class="wordmark" href="#about" aria-label="Yuhan Chen home">YC<span>.</span></a>
<nav aria-label="Main navigation"><a href="#about">About</a><a href="#updates">Updates</a><a href="#publications">Publications</a><a href="#experience">Experience</a><a href="#education">Education</a></nav>
<button class="theme-toggle" type="button" aria-label="Switch color theme" title="Switch color theme"><span aria-hidden="true">◐</span></button></div></header>
<main id="main">
<section class="about" id="about" aria-labelledby="page-title">
<div class="identity"><span class="portrait-frame"><img class="portrait" src="assets/portrait-hd.jpg" alt="Yuhan Chen" width="140" height="140"></span><p class="eyebrow">Research Assistant</p><h1 id="page-title">Yuhan Chen</h1><p class="affiliation">Nanyang Technological <br>University, Singapore</p><p class="email"><strong>Contact:</strong> <a href="mailto:yuhanchen240@gmail.com">yuhanchen240@gmail.com</a></p><div class="profile-links"><a href="https://scholar.google.com/citations?user=FnFS63IAAAAJ&amp;hl=en"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2 0 10l4 2.7V20h2v-6l6 4 10-6.7V19h2v-9L12 2Z" fill="currentColor"/><path d="M7 17v3c3 2.5 7 2.5 10 0v-3l-5 3.3L7 17Z" fill="currentColor"/></svg><span>Google Scholar</span></a><a href="https://www.semanticscholar.org/author/Yuhan-Chen/2266420263"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 6C9 3 5 3 2 4v15c4-1 7 0 10 2 3-2 6-3 10-2V4c-3-1-7-1-10 2Z"/><path d="M12 6v15M5 8c2 0 3 .4 4 1M5 12c2 0 3 .4 4 1M15 9c1-.6 2-1 4-1M15 13c1-.6 2-1 4-1"/></svg><span>Semantic Scholar</span></a><a href="https://github.com/Fiorina1212"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 .8a11.2 11.2 0 0 0-3.54 21.83c.56.1.77-.24.77-.54v-2.1c-3.12.68-3.78-1.33-3.78-1.33-.51-1.3-1.24-1.65-1.24-1.65-1.02-.7.08-.69.08-.69 1.13.08 1.72 1.16 1.72 1.16 1 1.72 2.62 1.22 3.26.93.1-.73.4-1.22.71-1.5-2.49-.29-5.11-1.25-5.11-5.54 0-1.22.44-2.22 1.15-3-.12-.28-.5-1.42.11-2.96 0 0 .94-.3 3.08 1.15a10.7 10.7 0 0 1 5.6 0c2.14-1.45 3.08-1.15 3.08-1.15.61 1.54.23 2.68.11 2.96.72.78 1.15 1.78 1.15 3 0 4.3-2.62 5.25-5.12 5.53.4.35.76 1.03.76 2.08v3.11c0 .3.2.65.77.54A11.2 11.2 0 0 0 12 .8Z"/></svg><span>GitHub</span></a></div></div>
<div class="introduction"><h2 class="eyebrow">About me</h2>
<p>I am a Research Assistant at <a href="https://www.ntu.edu.sg/">Nanyang Technological University (NTU)</a> in Singapore.</p>
<p>Previously, I was an Algorithm Engineer on Xiaomi’s AI Agent Research Team. I received my master’s degree in Artificial Intelligence from <a href="https://www.ruc.edu.cn/">Renmin University of China</a> and my bachelor’s degree in Automation from <a href="https://www.xmu.edu.cn/">Xiamen University</a>.</p>
<p>I develop <strong>efficient reinforcement learning methods</strong> and <strong>training systems</strong> that help language and multimodal agents learn from interaction and solve complex, multi-step tasks.</p>
<p class="contact-note">I am currently seeking <strong>research and engineering opportunities</strong> in these areas. I also welcome <strong>research discussions and collaborations</strong>. Please feel free to <a href="mailto:yuhanchen240@gmail.com">get in touch</a>.</p>
<div class="research-interests"><h3>Research interests</h3><ul><li>Agentic reinforcement learning &amp; post-training</li><li>Multimodal agents &amp; GUI interaction</li><li>Scalable &amp; efficient training systems</li></ul></div>
</div></section>
<section id="updates" class="section" aria-labelledby="updates-title"><div class="section-heading"><h2 id="updates-title">Recent updates</h2></div><ul class="updates"><li><time datetime="2026-11">Nov 2026</time><p><a href="#paper-progressive-rewards">PIECE</a> was accepted to <strong>WSDM 2027 Main</strong>. Learning complex GUI tasks with progressive rewards. Congratulations to Chaoran Zhang!</p></li><li><time datetime="2026-10">Oct 2026</time><p>Joined Nanyang Technological University as a Research Assistant.</p></li><li><time datetime="2026-08">Aug 2026</time><p><a href="https://arxiv.org/abs/2608.22847">GSAR</a> was accepted to <strong>EMNLP 2026 Main</strong>. Better feedback for training mobile GUI agents. Congratulations to Long Zhang!</p></li><li><time datetime="2026-04">Apr 2026</time><p><a href="https://arxiv.org/abs/2511.13091">STEP</a> was accepted to <strong>ACL 2026 Findings</strong>. Making multi-turn agent training more efficient.</p></li><li><span class="update-date">2025</span><p><a href="https://aclanthology.org/2025.acl-long.1123/">HoPE</a> was accepted to <strong>ACL 2025 Main</strong> and recognized as <strong>SAC Highlights</strong>. Helping language models make better use of longer contexts.</p></li><li><span class="update-date">2025</span><p>Received Xiaomi’s <strong>Engineering Mindset Award</strong>.</p></li></ul></section>
<section id="publications" class="section" aria-labelledby="publications-title"><div class="section-heading"><h2 id="publications-title">Publications</h2></div><p class="section-intro">Work in agent learning and language models. <span>* Equal contribution.</span></p><div class="publication-filters" hidden aria-label="Filter publications"><button type="button" class="active" data-filter="selected" aria-pressed="true">Selected</button><button type="button" data-filter="all" aria-pressed="false">All publications</button></div><p class="sr-only" id="filter-status" aria-live="polite"></p><div class="paper-list">PUBLICATIONS</div></section>
<section id="experience" class="section" aria-labelledby="experience-title"><div class="section-heading"><h2 id="experience-title">Experience</h2></div><div class="timeline"><article class="timeline-row"><div class="timeline-date">Oct 2026 — Present</div><div><h3>Nanyang Technological University</h3><p class="role">Research Assistant <span>· Singapore</span></p><p>Reinforcement learning for LLMs and multimodal agents, with a focus on efficient exploration, fine-grained credit assignment, and policy generalization in long-horizon tasks.</p></div></article><article class="timeline-row"><div class="timeline-date">Mar 2024 — Jun 2026</div><div><h3>Xiaomi · AI Agent Research Team</h3><p class="role">Algorithm Engineer <span>· Beijing, China</span></p><p>Developed asynchronous online RL infrastructure for multi-turn LLM and GUI agents on veRL, alongside STEP for policy optimization and GSAR for multimodal reward modeling. Earlier work focused on positional encoding, attention mechanisms, and length extrapolation through HoPE.</p><p class="award">Engineering Mindset Award, 2025</p></div></article></div></section>
<section id="education" class="section" aria-labelledby="education-title"><div class="section-heading"><h2 id="education-title">Education</h2></div><div class="timeline"><article class="timeline-row"><div class="timeline-date">Aug 2021 — Jun 2024</div><div><h3>Renmin University of China</h3><p class="role">Master’s Degree in Artificial Intelligence</p><p>Gaoling School of Artificial Intelligence · Beijing, China</p></div></article><article class="timeline-row"><div class="timeline-date">Aug 2017 — Jun 2021</div><div><h3>Xiamen University</h3><p class="role">Bachelor’s Degree in Automation</p><p>Xiamen, China</p></div></article></div></section>
</main><footer><div><strong>Yuhan Chen</strong><a href="mailto:yuhanchen240@gmail.com">yuhanchen240@gmail.com</a></div><span>Updated November 2026</span></footer></body></html>'''
page = page.replace('PUBLICATIONS', pubs)
page = page.replace('STYLES_VERSION', hashlib.sha256((ROOT / 'styles.css').read_bytes()).hexdigest()[:10])
page = page.replace('SCRIPT_VERSION', hashlib.sha256((ROOT / 'main.js').read_bytes()).hexdigest()[:10])
(ROOT / 'index.html').write_text(page)
print(f'Built index.html with {len(papers)} publications.')
