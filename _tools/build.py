#!/usr/bin/env python3
"""Regenerate the static site from _tools/content/* and the data below.

Usage:  python3 _tools/build.py      (run from the repository root)
Output is plain HTML committed to the repo; GitHub Pages serves it as-is.
Folders starting with "_" (this one, _drafts) are not published by GitHub Pages.
"""
import html, json, os, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "_tools" / "content"
ME = "Nazmul Karim"
UPDATED = "December 2026"

PROFILE = {
    "name": "Nazmul Karim",
    "role": "Senior Applied Scientist, SynthBee · Miami, FL",
    "email": "nazmul.karim170@gmail.com",
    "scholar": "https://scholar.google.com/citations?hl=en&user=mgi3sEgAAAAJ",
    "github": "https://github.com/nazmul-karim170",
    "linkedin": "https://www.linkedin.com/in/nazmul-karim-1b5805115/",
}

# ---------------------------------------------------------------- publications
# Order inside a year = display order. Slugs with a content folder get a paper page + blog post.
PUB_ORDER = [
    "agentic-ai-regulation", "psf-4d",
    "fip", "free-editor", "nft", "latenteditor",
    "c-sfda", "save",
    "unicon", "cnll", "rodd", "rf-spie",
    "odyssey", "spi-gan",
    "rl-ncs",
]
BADGE = {
    "agentic-ai-regulation": "Inf. Fusion", "psf-4d": "C&amp;G", "fip": "CCS", "free-editor": "ECCV",
    "nft": "ECCV", "latenteditor": "ECCV", "c-sfda": "CVPR", "save": "arXiv", "unicon": "CVPR",
    "cnll": "CVPRW", "rodd": "CVPRW", "rf-spie": "SPIE", "odyssey": "TIFS", "spi-gan": "arXiv",
    "rl-ncs": "MLSP",
}
EXTRA_PUBS = {
    "rf-spie": {
        "slug": "rf-spie",
        "title": "RF Signal Transformation and Classification using Deep Neural Networks",
        "authors": ["Umar Khalid", "Nazmul Karim", "Nazanin Rahnavard"],
        "equal_contribution": [],
        "venue_short": "SPIE 2022",
        "venue_full": "Big Data IV: Learning, Analytics, and Applications, SPIE, 2022",
        "year": 2022,
        "doi": "10.1117/12.2619076",
        "paper_url": "https://doi.org/10.1117/12.2619076",
        "arxiv": "2204.03564",
        "code_url": "https://github.com/umarkhalidAI/RF_Classification",
        "project_url": "",
        "bibtex": "@inproceedings{khalid2022rf,\n  title     = {RF Signal Transformation and Classification using Deep Neural Networks},\n  author    = {Khalid, Umar and Karim, Nazmul and Rahnavard, Nazanin},\n  booktitle = {Big Data IV: Learning, Analytics, and Applications},\n  publisher = {SPIE},\n  year      = {2022},\n  doi       = {10.1117/12.2619076}\n}",
    }
}
VENUE_LINE = {
    "agentic-ai-regulation": "Information Fusion, vol. 136, 2026",
    "psf-4d": "Computers & Graphics, vol. 138, 2026",
    "fip": "ACM Conference on Computer and Communications Security (CCS), 2024",
    "free-editor": "European Conference on Computer Vision (ECCV), 2024",
    "nft": "European Conference on Computer Vision (ECCV), 2024",
    "latenteditor": "European Conference on Computer Vision (ECCV), 2024",
    "c-sfda": "IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 2023",
    "save": "arXiv preprint, 2023",
    "unicon": "IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 2022",
    "cnll": "CVPR Workshops (CLVision), 2022",
    "rodd": "CVPR Workshops (Art of Robustness), 2022",
    "rf-spie": "Big Data IV: Learning, Analytics, and Applications (SPIE), 2022",
    "odyssey": "IEEE Transactions on Information Forensics and Security (TIFS), vol. 16, 2021",
    "spi-gan": "arXiv preprint, 2021",
    "rl-ncs": "IEEE International Workshop on Machine Learning for Signal Processing (MLSP), 2019",
}
UNDER_REVIEW = ["KEEN", "FROST", "What Can WiFi Say?"]

NEWS = [
    ("Dec 2026", 'Our survey <a href="papers/agentic-ai-regulation.html">Evaluating and Regulating Agentic AI</a> is published in <em>Information Fusion</em>.'),
    ("Oct 2026", 'US Patent 12,770,656 B2 granted, on text-guided video editing with image diffusion models (with UCF).'),
    ("Aug 2026", '<a href="papers/psf-4d.html">PSF-4D</a>, view-consistent 4D editing, is published in <em>Computers &amp; Graphics</em>.'),
    ("Jun 2025", 'US Patent 12,334,116 B2 granted, on text-guided video editing with image diffusion models (with UCF).'),
    ("Apr 2025", 'Joined SynthBee as a Senior Applied Scientist.'),
    ("Feb 2024", 'Joined Bosch Research (Pittsburgh) as a Research Scientist.'),
    ("Jul 2024", '<a href="papers/fip.html">FIP</a> accepted to ACM CCS 2024; <a href="papers/free-editor.html">Free-Editor</a>, <a href="papers/latenteditor.html">LatentEditor</a> and <a href="papers/nft.html">NFT</a> accepted to ECCV 2024.'),
    ("Nov 2023", 'Defended my Ph.D. dissertation at UCF.'),
]

EXPERIENCE = [
    ("Senior Applied Scientist", "SynthBee", "Apr 2025 – present",
     "Applied research on agentic AI and multimodal foundation models for 3D design."),
    ("Research Scientist", "Bosch Research, Pittsburgh, PA", "Feb 2024 – Apr 2025",
     "Research on multimodal sensor foundation models and world models for physical AI."),
    ("Postdoctoral Scientist", "Center for Research in Computer Vision (CRCV), University of Central Florida", "Nov 2023 – Feb 2024",
     "Text-driven 3D scene and video editing with diffusion models."),
    ("Applied Scientist Intern", "Amazon", "Summer 2023",
     "Camera pose estimation and image correspondence with self-supervised vision features (DINOv2)."),
    ("Research Intern", "SRI International", "Summer 2022",
     'Source-free domain adaptation; this work became <a href="papers/c-sfda.html">C-SFDA</a> (CVPR 2023).'),
    ("Graduate Research Assistant", "University of Central Florida", "2018 – 2023",
     "Robust and trustworthy deep learning: noisy labels, domain adaptation, out-of-distribution detection, backdoor attacks and defenses."),
    ("Lecturer", "Bangladesh University of Business and Technology (BUBT)", "2016 – 2018", ""),
    ("Machine Learning Researcher", "Semion Inc.", "2016 – 2017", ""),
]
EDUCATION = [
    ("Ph.D., Electrical Engineering", "University of Central Florida", "2018 – 2023",
     "Advised by Prof. Nazanin Rahnavard; co-advised by Prof. Mubarak Shah."),
    ("M.S., Computer Engineering", "University of Central Florida", "2018 – 2020", ""),
    ("B.Sc., Electrical and Electronic Engineering", "Bangladesh University of Engineering and Technology (BUET)", "2011 – 2016", ""),
]
PATENTS = [
    ("Image Diffusion Software/Framework for Text-Guided Video Editing", "US 12,770,656 B2", "Granted Oct 20, 2026",
     "University of Central Florida Research Foundation", "https://patents.google.com/patent/US12770656B2/en"),
    ("Image Diffusion Software/Framework for Text-Guided Video Editing", "US 12,334,116 B2", "Granted Jun 17, 2025",
     "University of Central Florida Research Foundation", "https://patents.google.com/patent/US12334116B2/en"),
    ("Systems and Methods for LLM-Assisted RF Perception", "US patent application", "Filed May 2026",
     "Robert Bosch GmbH", ""),
]
REVIEWING = [
    ("IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)", "2023, 2024, 2025"),
    ("European Conference on Computer Vision (ECCV)", "2024"),
    ("IEEE/CVF International Conference on Computer Vision (ICCV)", "2023"),
    ("Conference on Neural Information Processing Systems (NeurIPS)", "2022"),
    ("AAAI Conference on Artificial Intelligence", "2022"),
    ("IEEE Transactions on Information Forensics and Security (TIFS)", "2022"),
    ("IEEE Workshop on Machine Learning for Signal Processing (MLSP)", "2020"),
]
HONORS = [
    "ORC Doctoral Fellowship, University of Central Florida",
    "University Merit Scholarship",
    "Runner-up, Cadence DSP Design Contest",
]
OPEN_SOURCE = [
    ("UNICON", "https://github.com/nazmul-karim170/UNICON", "Learning with noisy labels via uniform selection and contrastive learning (CVPR 2022)."),
    ("C-SFDA", "https://github.com/nazmul-karim170/C-SFDA", "Curriculum-learning self-training for source-free domain adaptation (CVPR 2023)."),
    ("FIP", "https://github.com/nazmul-karim170/FIP", "Fisher-information-guided backdoor purification (ACM CCS 2024)."),
    ("NFT", "https://github.com/nazmul-karim170/NFT", "Augmented neural-mask fine-tuning for backdoor purification (ECCV 2024)."),
    ("Free-Editor", "https://github.com/nazmul-karim170/Free-Editor", "Training-free, text-driven 3D scene editing (ECCV 2024)."),
    ("SAVE", "https://github.com/nazmul-karim170/SAVE", "Spectral-shift-aware adaptation of image diffusion models for text-driven video editing."),
    ("SPF-4D", "https://github.com/nazmul-karim170/SPF-4D", "Code for PSF-4D, view-consistent 4D editing (work in progress)."),
    ("CNLL", "https://github.com/nazmul-karim170/CNLL", "Continual learning with noisy labels (CVPR 2022 Workshops)."),
    ("SPI-GAN", "https://github.com/nazmul-karim170/SPI-GAN", "Single-pixel imaging reconstruction with a GAN."),
    ("RL-NCS", "https://github.com/nazmul-karim170/RL-NCS", "Reinforcement-learning-driven non-uniform compressed sensing (IEEE MLSP 2019)."),
]

NAV = [("index.html", "Home"), ("publications.html", "Publications"), ("projects.html", "Projects"),
       ("blog/index.html", "Blog"), ("experience.html", "Experience"), ("patents.html", "Patents"),
       ("service.html", "Service"), ("cv.html", "CV")]

e = html.escape

def page(path, title, body, desc="", active=None):
    depth = path.count("/")
    r = "../" * depth
    cur = ' aria-current="page"'
    nav = "\n".join(
        f'<a href="{r}{href}"{cur if href == active else ""}>{label}</a>' for href, label in NAV)
    full_title = f"{title} | {PROFILE['name']}" if title != PROFILE["name"] else title
    out = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc or 'Nazmul Karim, Ph.D. -- research on agentic AI, multimodal foundation models, world models, 3D/video generation and AI security.')}">
<meta name="color-scheme" content="light dark">
<link rel="stylesheet" href="{r}assets/css/style.css">
<link rel="icon" href="data:,">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
<a class="site-title" href="{r}index.html">Nazmul Karim</a>
<nav class="nav" aria-label="Main">
{nav}
</nav>
</div></header>
<main id="main"><div class="wrap">
{body}
</div></main>
<footer class="site-footer"><div class="wrap">
&copy; 2026 Nazmul Karim &middot; Last updated {UPDATED}
</div></footer>
</body>
</html>
"""
    dest = ROOT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out, encoding="utf-8")

def load_pubs():
    pubs = {}
    for slug in PUB_ORDER:
        if slug in EXTRA_PUBS:
            m = dict(EXTRA_PUBS[slug]); m["has_post"] = False
        else:
            m = json.loads((CONTENT / slug / "meta.json").read_text(encoding="utf-8"))
            m["has_post"] = True
        m["badge"] = BADGE[slug]
        v = m["venue_short"]
        m["venue_disp"] = v if str(m["year"]) in v else f"{v}, {m['year']}"
        img = ROOT / "assets" / "img" / "papers" / f"{slug}.jpg"
        m["image"] = f"assets/img/papers/{slug}.jpg" if img.exists() else ""
        pubs[slug] = m
    return pubs

def authors_html(m):
    eq = set(m.get("equal_contribution") or [])
    parts = []
    for a in m["authors"]:
        s = e(a) + ("*" if a in eq else "")
        parts.append(f'<span class="me">{s}</span>' if a == ME else s)
    out = ", ".join(parts)
    return out

def links_html(m, r, bib_toggle=True, show_page=True):
    L = []
    if show_page and m["has_post"]:
        L.append(f'<a href="{r}papers/{m["slug"]}.html">details</a>')
    if m.get("paper_url"):
        L.append(f'<a href="{e(m["paper_url"])}">paper</a>')
    if m.get("arxiv") and "arxiv.org" not in (m.get("paper_url") or ""):
        L.append(f'<a href="https://arxiv.org/abs/{e(m["arxiv"])}">arXiv</a>')
    if m.get("code_url"):
        L.append(f'<a href="{e(m["code_url"])}">code</a>')
    if m.get("project_url"):
        L.append(f'<a href="{e(m["project_url"])}">project</a>')
    if m["has_post"]:
        L.append(f'<a href="{r}blog/{m["slug"]}.html">blog</a>')
    if bib_toggle and m.get("bibtex"):
        L.append(f'<details class="bib"><summary>BibTeX</summary><pre>{e(m["bibtex"])}</pre></details>')
    return '<div class="pub-links">' + "\n".join(L) + "</div>"

def pub_item(m, r):
    t = e(m["title"])
    if m["has_post"]:
        t = f'<a href="{r}papers/{m["slug"]}.html">{t}</a>'
    note = ' <span class="note">(* equal contribution)</span>' if m.get("equal_contribution") else ""
    return f"""<li class="pub">
<div class="pub-title">{t}</div>
<div class="pub-authors">{authors_html(m)}{note}</div>
<div class="pub-venue"><span class="badge{' plain' if m['badge']=='arXiv' else ''}">{m['badge']}</span>{e(VENUE_LINE[m['slug']])}</div>
{links_html(m, r)}
</li>"""

def write_bibs(pubs):
    for s, m in pubs.items():
        if m.get("bibtex"):
            (ROOT / "bib").mkdir(exist_ok=True)
            (ROOT / "bib" / f"{s}.bib").write_text(m["bibtex"].rstrip() + "\n", encoding="utf-8")

def wrap_tables(h):
    h = re.sub(r'<table class="results">', '<div class="table-scroll"><table class="results">', h)
    return h.replace("</table>", "</table></div>")

def build_home(pubs):
    news = "\n".join(f'<li><time>{d}</time><span>{t}</span></li>' for d, t in NEWS)
    sel = ["fip", "free-editor", "nft", "c-sfda", "unicon", "agentic-ai-regulation"]
    selected = "\n".join(pub_item(pubs[s], "") for s in sel)
    body = f"""
<section class="intro">
<img src="assets/img/photo.jpg" alt="Portrait of Nazmul Karim" width="300" height="300">
<div>
<h1>Nazmul Karim, Ph.D.</h1>
<div class="role">{e(PROFILE['role'])}</div>
<p>I am a Senior Applied Scientist at SynthBee, working on agentic AI and multimodal foundation models. Before that I was a Research Scientist at Bosch Research in Pittsburgh, working on multimodal sensor foundation models and world models, and a Postdoctoral Scientist at the <a href="https://www.crcv.ucf.edu/">Center for Research in Computer Vision</a>, University of Central Florida.</p>
<p>I received my Ph.D. in Electrical Engineering from UCF in 2023, advised by <a href="https://www.ece.ucf.edu/person/nazanin-rahnavard/">Prof. Nazanin Rahnavard</a> and co-advised by <a href="https://www.crcv.ucf.edu/person/mubarak-shah/">Prof. Mubarak Shah</a>. My doctoral work was on robust and trustworthy learning: noisy labels, domain adaptation, out-of-distribution detection, and backdoor attacks and defenses. Since then I have worked on generative models for 3D scenes and video, and on models that perceive and act in the physical world.</p>
<div class="links">
<a href="mailto:{PROFILE['email']}">Email</a>
<a href="{PROFILE['scholar']}">Google Scholar</a>
<a href="{PROFILE['github']}">GitHub</a>
<a href="{PROFILE['linkedin']}">LinkedIn</a>
<a href="cv.html">CV</a>
</div>
</div>
</section>

<h2>Research interests</h2>
<ul class="interests">
<li>Agentic AI: tool use, multi-agent systems, verifiable rewards</li>
<li>Multimodal foundation models</li>
<li>Physical AI and world models</li>
<li>Video and 3D generation and editing</li>
<li>AI security: backdoors, robustness, trustworthy learning</li>
</ul>

<h2>News</h2>
<ul class="news">
{news}
</ul>

<h2>Selected publications</h2>
<ul class="pub-list">
{selected}
</ul>
<p class="small"><a href="publications.html">All publications &rarr;</a></p>
"""
    page("index.html", PROFILE["name"], body, active="index.html")

def build_publications(pubs):
    years = {}
    for s in PUB_ORDER:
        years.setdefault(pubs[s]["year"], []).append(pubs[s])
    parts = ['<h1>Publications</h1>',
             f'<p class="muted">* denotes equal contribution. Also see <a href="{PROFILE["scholar"]}">Google Scholar</a>.</p>',
             '<h2 id="under-review">Under review</h2><ul class="pub-list">']
    for t in UNDER_REVIEW:
        parts.append(f'<li class="pub"><div class="pub-title">{e(t)}</div><div class="pub-venue"><span class="badge plain">Under review</span></div></li>')
    parts.append("</ul>")
    for y in sorted(years, reverse=True):
        parts.append(f'<h2 id="y{y}">{y}</h2><ul class="pub-list">')
        parts += [pub_item(m, "") for m in years[y]]
        parts.append("</ul>")
    page("publications.html", "Publications", "\n".join(parts), active="publications.html")

def paper_header(m, r, kicker):
    note = '<p class="small muted">* equal contribution</p>' if m.get("equal_contribution") else ""
    return f"""<div class="kicker">{kicker}</div>
<h1>{e(m['title'])}</h1>
<p class="byline">{authors_html(m)}</p>
{note}
<p class="muted small"><span class="badge">{m['badge']}</span>{e(m['venue_full'])}</p>
{links_html(m, r, bib_toggle=False, show_page=False)}
"""

def build_paper_pages(pubs):
    for s, m in pubs.items():
        if not m["has_post"]:
            continue
        post = (CONTENT / s / "post.html").read_text(encoding="utf-8")
        fig = re.search(r'<figure class="diagram">.*?</figure>', post, re.S)
        teaser = ""
        if m["image"]:
            teaser = f'<figure class="teaser"><img src="../{m["image"]}" alt="Overview figure from the {e(m["title"])} paper" loading="lazy"><figcaption>Overview figure from the paper.</figcaption></figure>'
        body = f"""<article>
{paper_header(m, '../', 'Paper &middot; ' + e(m['venue_disp']))}
<div class="tldr"><strong>TL;DR</strong> {e(m['tldr'])}</div>
{teaser}
<h2>Abstract</h2>
<p>{e(m['abstract'])}</p>
<h2>Method at a glance</h2>
{fig.group(0) if fig else ''}
<p>A longer, plain-language walkthrough of the problem, method, results and limitations is in the <a href="../blog/{s}.html">blog post</a>.</p>
<h2>BibTeX</h2>
<pre>{e(m['bibtex'])}</pre>
<p class="small"><a href="../bib/{s}.bib" download>Download .bib</a></p>
</article>"""
        page(f"papers/{s}.html", m["title"], body, desc=m["tldr"], active="publications.html")

def build_blog(pubs):
    items = []
    for s in PUB_ORDER:
        m = pubs[s]
        if not m["has_post"]:
            continue
        post = wrap_tables((CONTENT / s / "post.html").read_text(encoding="utf-8"))
        heads = re.findall(r'<section id="([^"]+)">\s*<h2>(.*?)</h2>', post)
        toc = " &middot; ".join(f'<a href="#{i}">{h}</a>' for i, h in heads + [("bibtex", "BibTeX")])
        body = f"""<article class="post">
{paper_header(m, '../', 'Research note &middot; ' + e(m['venue_disp']))}
<div class="tldr"><strong>TL;DR</strong> {e(m['tldr'])}</div>
<nav class="toc" aria-label="Sections">{toc}</nav>
{post}
<section id="bibtex"><h2>BibTeX</h2>
<pre>{e(m['bibtex'])}</pre>
</section>
<p class="small"><a href="../papers/{s}.html">&larr; Paper page</a> &middot; <a href="index.html">All posts</a></p>
</article>"""
        page(f"blog/{s}.html", m["title"], body, desc=m["tldr"], active="blog/index.html")
        items.append(f'<li><div class="name"><a href="{s}.html">{e(m["title"])}</a></div><div class="small muted">{e(m["venue_disp"])}</div><div>{e(m["tldr"])}</div></li>')
    body = ('<h1>Blog</h1><p class="muted">Plain-language notes on each paper: the problem, the key idea, '
            'the main results (with table references to the paper) and honest limitations.</p>'
            '<ul class="cards">' + "\n".join(items) + "</ul>")
    page("blog/index.html", "Blog", body, active="blog/index.html")

def build_projects():
    oss = "\n".join(f'<li><div class="name"><a href="{u}">{e(n)}</a></div><div>{d}</div></li>' for n, u, d in OPEN_SOURCE)
    body = f"""<h1>Projects</h1>

<h2>physim-wm: a physics-grounded world model for robot pushing</h2>
<p>An action-conditioned diffusion world model of a tabletop pushing robot, grounded in MuJoCo physics state. Pixel world models look sharp for a few steps and then drift into physically impossible scenes: the box sinks into the table, hovers, or jumps between frames. In simulation the true object state is free, so physim-wm trains a compact DIAMOND-style EDM denoiser for continuous pusher actions and adds two things: a state head on the U-Net bottleneck that regresses the next object state, and differentiable penetration, floating and teleport violation losses. The losses act both on the state head and on the state a frozen probe reads from the generated frame, so the image itself has to look physical.</p>
<ul>
<li>MuJoCo scene and scripted pushing policy in the repository, with ground-truth object state for every frame.</li>
<li>Fair evaluation: physical violations are scored by a separate probe trained on a disjoint split, so the model cannot game its own training probe; image quality (PSNR, SSIM, LPIPS) is measured at several rollout horizons.</li>
<li>Three ablations: baseline, state head only, and full physics losses.</li>
</ul>
<p class="muted small">Status: training and evaluation in progress; results will be added when the runs finish.</p>
<p class="todo">TODO: the physim-wm repository is currently private. Make it public and add the link here.</p>

<h2>PhysiCheck <span class="status">In progress</span></h2>
<p>PhysiCheck is a benchmark in development for checking whether generated videos and world-model rollouts obey basic physical common sense, such as object permanence, contact and plausible motion, rather than only looking realistic frame by frame. Details and results will be shared when the benchmark is released.</p>
<p class="todo">TODO: confirm this one-paragraph description of PhysiCheck.</p>

<h2>Open-source code</h2>
<ul class="cards">
{oss}
</ul>
<p class="small">More on <a href="{PROFILE['github']}">GitHub</a>.</p>
"""
    page("projects.html", "Projects", body, active="projects.html")

def entries(rows):
    out = []
    for what, where, when, desc in rows:
        d = f'<div class="desc">{desc}</div>' if desc else ""
        out.append(f'<li class="entry"><div><div class="what">{e(what)}</div><div class="where">{e(where)}</div></div><div class="when">{e(when)}</div>{d}</li>')
    return '<ul class="entries">' + "\n".join(out) + "</ul>"

def build_experience():
    body = "<h1>Experience</h1>" + entries(EXPERIENCE) + "<h2>Education</h2>" + entries(EDUCATION)
    page("experience.html", "Experience", body, active="experience.html")

def build_patents():
    rows = []
    for title, num, status, assignee, url in PATENTS:
        t = f'<a href="{url}">{e(title)}</a>' if url else e(title)
        rows.append(f'<li class="entry"><div><div class="what">{t}</div><div class="where">{e(num)} &middot; {e(assignee)}</div></div><div class="when">{e(status)}</div></li>')
    body = ("<h1>Patents</h1><ul class=\"entries\">" + "\n".join(rows) + "</ul>"
            '<p class="todo">TODO: replace the two granted-patent titles with the exact titles printed on each patent.</p>')
    page("patents.html", "Patents", body, active="patents.html")

def build_service():
    rows = "\n".join(f'<li class="entry"><div><div class="what">{e(v)}</div></div><div class="when">{e(y)}</div></li>' for v, y in REVIEWING)
    hon = "\n".join(f"<li>{e(h)}</li>" for h in HONORS)
    body = f'<h1>Service</h1><h2>Reviewing</h2><ul class="entries">{rows}</ul><h2>Honors</h2><ul>{hon}</ul>'
    page("service.html", "Service", body, active="service.html")

def build_cv():
    body = f"""<h1>Curriculum vitae</h1>
<p><a href="cv.pdf">Download CV (PDF)</a></p>
<h2>Summary</h2>
<p>Senior Applied Scientist working on agentic AI, multimodal foundation models and computer vision. Ph.D. in Electrical Engineering, University of Central Florida (2023).</p>
<h2>Education</h2>{entries(EDUCATION)}
<h2>Experience</h2>{entries([(a, b, c, "") for a, b, c, _ in EXPERIENCE])}
<p>Publications, patents and service are listed on their own pages: <a href="publications.html">publications</a>, <a href="patents.html">patents</a>, <a href="service.html">service</a>.</p>
"""
    page("cv.html", "CV", body, active="cv.html")

def main():
    pubs = load_pubs()
    write_bibs(pubs)
    build_home(pubs); build_publications(pubs); build_paper_pages(pubs); build_blog(pubs)
    build_projects(); build_experience(); build_patents(); build_service(); build_cv()
    nf = ROOT / "404.html"
    page("404.html", "Not found", '<h1>Page not found</h1><p><a href="/">Go to the home page</a>.</p>')
    print("built")

if __name__ == "__main__":
    main()
