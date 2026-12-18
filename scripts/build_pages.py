# Generates index.html, publications.html, research.html and cv.html.
# Edit the text here, then run: python3 scripts/build_pages.py .
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)

ICON = {
 "mail": "M20 4H4c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4-8 5-8-5V6l8 5 8-5v2z",
 "cv": "M14 2H6c-1.1 0-2 .9-2 2v16c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V8l-6-6zm2 16H8v-2h8v2zm0-4H8v-2h8v2zm-3-5V3.5L18.5 9H13z",
 "scholar": "M5.242 13.769L0 9.5 12 0l12 9.5-5.242 4.269C17.548 11.249 14.978 9.5 12 9.5c-2.977 0-5.548 1.748-6.758 4.269zM12 10a7 7 0 1 0 0 14 7 7 0 0 0 0-14z",
 "github": "M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12",
 "orcid": "M12 0C5.372 0 0 5.372 0 12s5.372 12 12 12 12-5.372 12-12S18.628 0 12 0zM7.369 4.378c.525 0 .947.431.947.947s-.422.947-.947.947a.95.95 0 0 1-.947-.947c0-.525.422-.947.947-.947zm-.722 3.038h1.444v10.041H6.647V7.416zm3.562 0h3.9c3.712 0 5.344 2.653 5.344 5.025 0 2.578-2.016 5.025-5.325 5.025h-3.919V7.416zm1.444 1.303v7.444h2.297c3.272 0 4.022-2.484 4.022-3.722 0-2.016-1.284-3.722-4.097-3.722h-2.222z",
 "linkedin": "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z",
}

def btn(icon, label, href, cls="btn"):
    return f'<a class="{cls}" href="{href}"><svg viewBox="0 0 24 24"><path d="{ICON[icon]}"/></svg>{label}</a>'

SOCIAL = "\n        ".join([
    btn("mail", "Email", "mailto:umairharoon@ub.edu"),
    btn("cv", "CV", "data/Umair_Haroon_CV.pdf"),
    btn("scholar", "Google Scholar", "https://scholar.google.com/citations?user=F0oIOJQAAAAJ&amp;hl=en"),
    btn("github", "GitHub", "https://github.com/umairharon"),
    btn("linkedin", "LinkedIn", "https://www.linkedin.com/in/umair-haroon-8729611ab/"),
    btn("orcid", "ORCID", "https://orcid.org/0000-0002-1449-1838"),
])

PAGES = [("index.html", "Home"), ("publications.html", "Publications"), ("research.html", "Research"), ("cv.html", "CV")]

def page(fname, title, desc, body, scripts=True):
    nav = "\n".join(
        f'        <li><a href="{f}"{" class=\"active\"" if f == fname else ""}>{n}</a></li>' for f, n in PAGES)
    head_title = "Umair Haroon" if fname == "index.html" else f"{title} · Umair Haroon"
    js = '\n<script src="js/site.js"></script>' if scripts else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{head_title}</title>
  <meta name="author" content="Umair Haroon">
  <meta name="description" content="{desc}">
  <link rel="stylesheet" href="stylesheet.css">
  <link rel="icon" href="images/UmairHaroon.png">
</head>
<body>
<nav class="nav">
  <div class="container">
    <a class="brand" href="index.html">Umair Haroon</a>
    <button class="nav-toggle" aria-label="Menu"><span></span><span></span><span></span></button>
    <ul class="nav-links">
{nav}
    </ul>
  </div>
</nav>

<main class="container">
{body}
</main>

<footer>
  <div class="container">
    <span>© 2026 Umair Haroon · University of Barcelona</span>
    <span><a href="mailto:umairharoon@ub.edu">umairharoon@ub.edu</a> · <a href="https://orcid.org/0000-0002-1449-1838">ORCID 0000-0002-1449-1838</a></span>
  </div>
</footer>{js}
</body>
</html>
"""

# ---------------------------------------------------------------- home
home = f"""  <section class="hero">
    <img class="avatar" src="images/UmairHaroon.png" alt="Umair Haroon">
    <div>
      <h1>Umair Haroon</h1>
      <div class="role">Postdoctoral Researcher in Computer Vision &amp; 3D Reconstruction</div>
      <div class="affil">AIBA Lab, Department of Mathematics and Computer Science, <a href="https://www.ub.edu/web/portal/en/">University of Barcelona</a></div>
      <div class="social">
        {SOCIAL}
      </div>
    </div>
  </section>

  <h2 class="section">About</h2>
  <p>
    I am a postdoctoral researcher in the AIBA Lab at the University of Barcelona, working with
    <a href="https://scholar.google.com/citations?user=p_MCjd4AAAAJ&amp;hl=en">Prof. Petia Radeva</a>.
    I completed my PhD in Computer Science at the University of Barcelona in 2026, supervised by Prof. Petia Radeva and
    <a href="https://scholar.google.com/citations?user=hkriDdcAAAAJ&amp;hl=en&amp;oi=ao">Prof. Ricardo Marques</a>.
    My research is on <b>3D reconstruction and volume estimation from 2D images</b>, combining Structure from Motion,
    point clouds and Neural Radiance Fields to recover accurate, metrically scaled 3D models of real objects, with
    food and dietary assessment as the main application.
  </p>
  <p>
    With my collaborators I released <a href="https://doi.org/10.6084/m9.figshare.31158847">FoodKit</a>, a public benchmark of
    multi-view food videos with camera poses, 3D reconstructions and volume ground truth, and our teams won the MetaFood CVPR Challenge
    twice (2024 and 2026) and were runner-up in 2025.
  </p>
  <p>
    Before my PhD, I received my Master's in Software Convergence from
    <a href="https://eng.sejong.ac.kr/index.do">Sejong University</a>, Seoul, where I worked in the Intelligent Media Lab
    on human action and interaction recognition, video anomaly detection and video summarization. Earlier, I built
    real-time embedded vision systems on Raspberry Pi and Arduino at Islamia College Peshawar.
  </p>
  <div class="interests">
    <span class="tag">3D Reconstruction</span><span class="tag">Neural Radiance Fields</span>
    <span class="tag">Structure from Motion</span><span class="tag">Point Clouds</span>
    <span class="tag">Food Volume Estimation</span><span class="tag">Multimodal AI</span><span class="tag">Edge AI</span><span class="tag">Video Understanding</span>
  </div>

  <h2 class="section">News</h2>
  <ul class="news">
    <li><span class="when">Dec 2026</span><span>🎓 Started as a <b>postdoctoral researcher</b> in the AIBA Lab with Prof. Petia Radeva, after completing my <b>PhD in Computer Science</b> at the University of Barcelona.</span></li>
    <li><span class="when">2026</span><span>🥇 Our team PerBite won <b>1st place</b> in the MetaFood CVPR 2026 Challenge: Continuous 3D Reconstruction While Eating.</span></li>
    <li><span class="when">Mar 2026</span><span>Oral presentation of PreVolE at VISAPP 2026.</span></li>
    <li><span class="when">2026</span><span><a href="https://doi.org/10.1038/s41598-026-38756-5">VolE</a> is published in <i>Scientific Reports</i>, together with the public <a href="https://doi.org/10.6084/m9.figshare.31158847">FoodKit dataset</a> (8.76 GB).</span></li>
    <li><span class="when">2026</span><span>The MetaFood challenge paper is published in the <i>IEEE Journal of Biomedical and Health Informatics</i>.</span></li>
    <li><span class="when">2026</span><span><a href="https://doi.org/10.1016/j.eswa.2026.135234">BenchSeg</a> is published in <i>Expert Systems with Applications</i>.</span></li>
    <li><span class="when">2026</span><span>VolE-Complete is published in the <i>Journal of Image and Graphics</i>; PreVolE appears in the VISAPP 2026 proceedings.</span></li>
    <li><span class="when">Dec 2025</span><span>Poster of VolE at the Deep Learning Barcelona Symposium (DLBCN 2025).</span></li>
    <li><span class="when">Oct 2025</span><span>Oral presentation of VolE-Complete at ICMV 2025.</span></li>
    <li><span class="when">Sep 2025</span><span>Oral presentation of VolE++ at CAIP 2025; poster of VolE at ACMCV 2025.</span></li>
    <li><span class="when">Jul 2025</span><span>Oral presentation of our NeRF paper at IbPRIA 2025.</span></li>
    <li><span class="when">Jun 2025</span><span>🥈 Our team OneVol was <b>runner-up</b> in the MetaFood CVPR 2025 Challenge (oral), and VolTex was presented at the CVPR 2025 MetaFood Workshop.</span></li>
    <li><span class="when">Oct 2024</span><span>Oral presentation of MVSBoost at CCIA 2024, Barcelona.</span></li>
    <li><span class="when">Jun 2024</span><span>🥇 Our team VolETA won <b>1st place</b> in the MetaFood CVPR 2024 Challenge on physically informed 3D food reconstruction (oral).</span></li>
    <li><span class="when">2022</span><span>Started my PhD at the University of Barcelona with an FI-SDUR pre-doctoral scholarship.</span></li>
  </ul>

  <h2 class="section">Selected Publications</h2>
  <div id="selected-pubs"><p>Loading…</p></div>
  <p style="margin-top:16px"><a class="btn primary" href="publications.html">All publications →</a></p>
"""

# ---------------------------------------------------------------- publications
pubs = """  <div class="page-head">
    <h1>Publications</h1>
    <p>Click a figure to enlarge it.</p>
  </div>
  <div class="stats" id="pub-stats"></div>
  <p class="sync" id="pub-sync"></p>
  <div class="filters" id="pub-filters"></div>
  <div id="pub-list"><p>Loading…</p></div>
"""

# ---------------------------------------------------------------- research
research = """  <div class="page-head">
    <h1>Research</h1>
    <p>Research areas, funded projects and collaborators.</p>
  </div>

  <h2 class="section">Research Areas</h2>
  <div class="areas">
    <div class="area">
      <h3>Food 3D Reconstruction &amp; Volume Estimation</h3>
      <p>Metrically scaled 3D models of food from phone videos and few images, for automatic dietary assessment (VolE, VolE++, VolE-Complete, PreVolE, VolETA, VolTex, PerBite).</p>
    </div>
    <div class="area">
      <h3>Neural Rendering &amp; Multi-View Geometry</h3>
      <p>Camera pose estimation, Structure from Motion, multi-view stereo and NeRF for unbounded scenes (Pre-NeRF 360, MVSBoost) and food video segmentation (BenchSeg).</p>
    </div>
    <div class="area">
      <h3>Video Understanding</h3>
      <p>Human action and interaction recognition, anomaly detection and surveillance video prioritization with CNN and sequence models.</p>
    </div>
  </div>

  <h2 class="section">Datasets &amp; Resources</h2>
  <div class="item">
    <div class="item-head"><h3><a href="https://doi.org/10.6084/m9.figshare.31158847">FoodKit Dataset</a></h3><span class="when">Figshare · 8.76 GB</span></div>
    <p>Public benchmark for depth-free and reference-free food 3D reconstruction and volume estimation: multi-view food video sequences with camera poses, 3D reconstructions and volume ground truth.</p>
    <div class="meta">DOI: 10.6084/m9.figshare.31158847 · Code: <a href="https://github.com/GCVCG/VolE">github.com/GCVCG/VolE</a> · <a href="VolE/">VolE project page</a></div>
  </div>
  <div class="item">
    <div class="item-head"><h3>MetaFood CVPR Challenges</h3><span class="when">2024 – 2026</span></div>
    <p>🥇 1st place, MetaFood CVPR 2026 Challenge on continuous 3D reconstruction while eating (team PerBite). 🥇 1st place, MetaFood CVPR 2024 Challenge on physically informed 3D food reconstruction (team VolETA). 🥈 Runner-up, MetaFood CVPR 2025 Challenge on 3D reconstruction from monocular multi-food images (team OneVol).</p>
  </div>

  <h2 class="section">Research Projects</h2>
  <div class="item">
    <div class="item-head"><h3>IDEATE (PID2022-141566NB-I00)</h3><span class="when">University of Barcelona · Researcher</span></div>
    <p>AI-driven 3D reconstruction, food volume estimation and biomedical imaging. I developed and evaluated deep-learning and 3D computer-vision methods for food reconstruction and volume estimation, including point-cloud processing and NeRF-based approaches.</p>
    <div class="meta">MICINN/AEI/FEDER and European Union NextGenerationEU/PRTR</div>
  </div>
  <div class="item">
    <div class="item-head"><h3>DeepFoodVol</h3><span class="when">University of Barcelona · Researcher</span></div>
    <p>AI-driven 3D reconstruction and food volume estimation from images. I contributed to the design, implementation and evaluation of the computer-vision pipelines.</p>
    <div class="meta">MICINN/AEI/FEDER and European Union NextGenerationEU/PRTR</div>
  </div>
  <div class="item">
    <div class="item-head"><h3>A-BMC</h3><span class="when">University of Barcelona · Researcher</span></div>
    <p>AI-driven 3D reconstruction, food volume estimation and biomedical imaging. I contributed to model development, multimodal data analysis, experimental evaluation and dissemination.</p>
    <div class="meta">MICINN/AEI/FEDER and European Union NextGenerationEU/PRTR</div>
  </div>
  <div class="item">
    <div class="item-head"><h3>MUSAE</h3><span class="when">University of Barcelona · Participating researcher</span></div>
    <p>A human-centred factory for sustainable technological development driven by the arts. I worked on digital technology solutions in the food domain for human and planetary wellbeing.</p>
    <div class="meta">EU Horizon Europe research and innovation programme</div>
  </div>
  <div class="item">
    <div class="item-head"><h3>Multi-view Video Data Analysis for Smart-City Intelligent Surveillance</h3><span class="when">Sejong University · Participating researcher</span></div>
    <p>Deep-learning models for video analysis, anomaly detection and surveillance tasks.</p>
    <div class="meta">Korea Research Foundation (KRF)</div>
  </div>
  <div class="item">
    <div class="item-head"><h3>AI-Convergence Technologies for Smart-City Industry Productivity Innovation</h3><span class="when">Sejong University · Participating researcher</span></div>
    <p>AI model implementation, data processing and evaluation for smart-city applications.</p>
    <div class="meta">Korea Institute for Advancement of Technology</div>
  </div>
  <div class="item">
    <div class="item-head"><h3>Personalized Video Content Summarization</h3><span class="when">Sejong University · Participating researcher</span></div>
    <p>Deep-learning-based video analysis and summarization methods.</p>
    <div class="meta">Korea Research Foundation (KRF)</div>
  </div>
  <div class="item">
    <div class="item-head"><h3>Real-Time Hand-Gesture Recognition for Hearing-Impaired People; Smart Home Automation</h3><span class="when">Islamia College Peshawar · Developer</span></div>
    <p>Embedded real-time systems on Raspberry Pi and Arduino integrating flex and other sensors, image processing and machine learning.</p>
    <div class="meta">Small-scale research projects · Completed</div>
  </div>

  <h2 class="section">Mentors</h2>
  <div class="people">
    <div class="person">
      <img src="images/Petia.png" alt="Petia Radeva">
      <div><a class="name" href="https://scholar.google.com/citations?user=p_MCjd4AAAAJ&amp;hl=en">Prof. Petia Radeva</a>
        <div class="desc">Postdoctoral mentor and PhD supervisor. Full Professor, University of Barcelona; head of the Computer Vision and Machine Learning group (CVMLUB); senior researcher at the Computer Vision Center.</div></div>
    </div>
    <div class="person">
      <img src="images/Professor_Ricardo.png" alt="Ricardo Marques">
      <div><a class="name" href="https://scholar.google.com/citations?user=hkriDdcAAAAJ&amp;hl=en&amp;oi=ao">Prof. Ricardo Marques</a>
        <div class="desc">PhD co-supervisor. Serra Húnter Lecturer, Department of Mathematics and Computer Science, University of Barcelona.</div></div>
    </div>
  </div>
"""

# ---------------------------------------------------------------- cv
cv = """  <div class="page-head">
    <h1>Curriculum Vitae</h1>
    <p style="margin-top:12px"><a class="btn primary" href="data/Umair_Haroon_CV.pdf">Download full CV (PDF)</a></p>
  </div>

  <h2 class="section">Education</h2>
  <div class="item">
    <div class="item-head"><h3>PhD in Computer Science</h3><span class="when">2022 – 2026</span></div>
    <div class="where">University of Barcelona, Spain</div>
    <p>3D reconstruction and volume estimation from 2D images. Supervisors: Prof. Petia Radeva and Prof. Ricardo Marques.</p>
  </div>
  <div class="item">
    <div class="item-head"><h3>Master's in Software Convergence</h3><span class="when">Mar 2020 – Feb 2022</span></div>
    <div class="where">Sejong University, Seoul, South Korea · GPA 4.33/4.5</div>
    <p>Thesis: <i>A Study of Human Interaction Recognition based on Dual-Stream Sequence Learning Framework</i>.</p>
  </div>
  <div class="item">
    <div class="item-head"><h3>Bachelor's in Computer Science</h3><span class="when">Sep 2014 – Aug 2018</span></div>
    <div class="where">Islamia College Peshawar, Pakistan · GPA 3.53/4.0</div>
    <p>Thesis: <i>Raspberry Pi Based Real-Time Hand-Gestures Recognition Using Flex Sensors</i>.</p>
  </div>

  <h2 class="section">Experience</h2>
  <div class="item">
    <div class="item-head"><h3>Postdoctoral Researcher</h3><span class="when">Dec 2026 – present</span></div>
    <div class="where">AIBA Lab, Department of Mathematics and Computer Science, University of Barcelona</div>
    <p>Research with Prof. Petia Radeva on 3D computer vision, NeRF, Structure from Motion and point clouds for food volume estimation and multimodal AI.</p>
  </div>
  <div class="item">
    <div class="item-head"><h3>Pre-doctoral Researcher</h3><span class="when">Sep 2022 – Nov 2026</span></div>
    <div class="where">AIBA Lab, Department of Mathematics and Computer Science, University of Barcelona</div>
    <p>Camera pose estimation and 3D reconstruction with NeRF, SfM and point-cloud processing to produce accurate, scaled 3D models for food volume estimation from images, including unbounded scenes and complex geometry.</p>
  </div>
  <div class="item">
    <div class="item-head"><h3>Research Assistant</h3><span class="when">Mar 2020 – Feb 2022</span></div>
    <div class="where">Intelligent Media Lab, Department of Digital Contents, Sejong University</div>
    <p>CNN, RNN, LSTM and GRU models for action, interaction and activity recognition, video summarization, violence and anomaly detection, and object detection.</p>
  </div>
  <div class="item">
    <div class="item-head"><h3>Research Assistant</h3><span class="when">Apr 2017 – Feb 2020</span></div>
    <div class="where">Digital Image Processing Lab, Department of Computer Science, Islamia College Peshawar</div>
    <p>IoT and embedded vision on Raspberry Pi and Arduino with multiple sensors, image processing and machine learning.</p>
  </div>

  <h2 class="section">Conference Presentations</h2>
  <ul class="news">
    <li><span class="when">Mar 2026</span><span><b>Oral</b> · PreVolE · VISAPP 2026, International Conference on Computer Vision Theory and Applications</span></li>
    <li><span class="when">Dec 2025</span><span><b>Poster</b> · VolE · Deep Learning Barcelona Symposium (DLBCN 2025)</span></li>
    <li><span class="when">Oct 2025</span><span><b>Oral</b> · VolE-Complete · International Conference on Machine Vision (ICMV 2025)</span></li>
    <li><span class="when">Sep 2025</span><span><b>Oral</b> · VolE++ · 15th International Conference on Computer Analysis of Images and Patterns (CAIP 2025)</span></li>
    <li><span class="when">Sep 2025</span><span><b>Poster</b> · VolE · Annual Catalan Meeting on Computer Vision (ACMCV 2025)</span></li>
    <li><span class="when">Jul 2025</span><span><b>Oral</b> · Enriching Unbounded Appearances for NeRF · 12th Iberian Conference on Pattern Recognition and Image Analysis (IbPRIA 2025)</span></li>
    <li><span class="when">Jun 2025</span><span><b>Oral</b> · OneVol: One-shot Food Volume Estimation and 3D Reconstruction · 2nd MetaFood CVPR Workshop Challenge (runner-up)</span></li>
    <li><span class="when">Jun 2025</span><span><b>Poster</b> · VolTex · 2nd MetaFood Workshop, CVPR 2025</span></li>
    <li><span class="when">Oct 2024</span><span><b>Oral</b> · MVSBoost · 26th International Conference of the Catalan Association for AI (CCIA 2024), Barcelona</span></li>
    <li><span class="when">Jun 2024</span><span><b>Oral</b> · VolETA · 1st MetaFood CVPR Workshop Challenge (winner)</span></li>
  </ul>

  <h2 class="section">Honours &amp; Awards</h2>
  <div class="item">
    <div class="item-head"><h3>🥇 1st Place, MetaFood CVPR 2026 Challenge</h3><span class="when">2026</span></div>
    <div class="where">Continuous 3D Reconstruction While Eating · Team PerBite (A. AlMughrabi, F. Al-Areqi, D. Fernández Gómez, U. Haroon, M. Bolaños, R. Marques, P. Radeva)</div>
  </div>
  <div class="item">
    <div class="item-head"><h3>🥈 Runner-up, MetaFood CVPR 2025 Challenge</h3><span class="when">Jun 2025</span></div>
    <div class="where">3D Reconstruction from Monocular Multi-Food Images · Team OneVol (A. AlMughrabi, U. Haroon, R. Marques, P. Radeva)</div>
  </div>
  <div class="item">
    <div class="item-head"><h3>🥇 1st Place, MetaFood CVPR 2024 Challenge</h3><span class="when">Jun 2024</span></div>
    <div class="where">Physically Informed 3D Food Reconstruction · Team VolETA (A. AlMughrabi, U. Haroon, R. Marques, P. Radeva)</div>
  </div>
  <div class="item">
    <div class="item-head"><h3>FI-SDUR Pre-doctoral Scholarship</h3><span class="when">2022</span></div>
    <div class="where">University of Barcelona</div>
  </div>
  <div class="item">
    <div class="item-head"><h3>Full Tuition Scholarship for Master's Degree</h3><span class="when">2020</span></div>
    <div class="where">Sejong University</div>
  </div>

  <h2 class="section">Skills</h2>
  <div class="skills">
    <span class="tag">3D Computer Vision</span><span class="tag">NeRF</span><span class="tag">Structure from Motion</span>
    <span class="tag">Point-Cloud Processing</span><span class="tag">Volume Estimation</span><span class="tag">Deep Learning</span>
    <span class="tag">Action &amp; Activity Recognition</span><span class="tag">Multimodal Data Analysis</span>
    <span class="tag">Multimodal AI</span><span class="tag">Edge AI</span><span class="tag">Python</span><span class="tag">PyTorch</span><span class="tag">Embedded AI (Raspberry Pi, Arduino)</span>
    <span class="tag">Scientific Writing</span>
  </div>

  <h2 class="section">Languages</h2>
  <p>Urdu (native) · English (C2) · Spanish (A1)</p>

  <h2 class="section">References</h2>
  <div class="item"><h3>Prof. Petia Radeva</h3><div class="where">Postdoctoral mentor and PhD Supervisor · Full Professor, University of Barcelona</div></div>
  <div class="item"><h3>Prof. Ricardo Marques</h3><div class="where">PhD Co-supervisor · Lecturer, University of Barcelona</div></div>
  <div class="item"><h3>Prof. Sung Wook Baik</h3><div class="where">Master's Supervisor · Professor and head of the Intelligent Media Lab, Sejong University</div></div>
  <div class="item"><h3>Prof. Khan Muhammad</h3><div class="where">Master's Co-supervisor · Sejong University</div></div>
  <div class="item"><h3>Prof. Muhammad Sajjad</h3><div class="where">Academic Advisor · Associate Professor, Islamia College Peshawar</div></div>
"""

D = "Umair Haroon, postdoctoral researcher at the University of Barcelona: 3D reconstruction, NeRF and food volume estimation."
(ROOT / "index.html").write_text(page("index.html", "Home", D, home), encoding="utf-8")
(ROOT / "publications.html").write_text(page("publications.html", "Publications", "Publications of Umair Haroon, synced with Google Scholar.", pubs), encoding="utf-8")
(ROOT / "research.html").write_text(page("research.html", "Research", "Research areas and projects of Umair Haroon.", research), encoding="utf-8")
(ROOT / "cv.html").write_text(page("cv.html", "CV", "Curriculum vitae of Umair Haroon.", cv), encoding="utf-8")
print("ok")
