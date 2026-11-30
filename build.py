def get_personal_data():
    name = ["Minyang", "Li"]
    email = "mli861@connect.hkust-gz.edu.cn"
    bio_text = f"""
                <p>
                    I am an undergraduate student in Artificial Intelligence at
                    <a href="https://www.hkust-gz.edu.cn/" target="_blank">The Hong Kong University of Science and Technology (Guangzhou)</a>, supervised by <a href="https://www.yingcong.me/" target="_blank">Prof. Ying-Cong Chen</a>.
                    I have spent wonderful times collaborating with <a href="https://scholar.google.com/citations?user=Vm1moSIAAAAJ&hl=en" target="_blank">Zhen Yang</a> in Prof. Chen's lab.
                    I was also privileged to be supervised by <a href="https://scholar.google.com/citations?user=kSU8IiQAAAAJ&hl=en" target="_blank">Dr. Qichun Yang</a> at the beginning of my research journey.
                    I am also supervised by <a href="https://finspire13.github.io/" target="_blank" rel="noopener noreferrer">Dr. Daochang Liu</a> from The University of Western Australia.
                    My research interests lie in embodied AI and physical intelligence, with a focus on world-action models (WAMs).
                </p>
                <p>
                    <span style="margin-right: 5px"><i class="far fa-envelope-open fa-lg"></i> {email}</span>
                    <a href="https://scholar.google.com/citations?user=iahnRcgAAAAJ&hl=zh-CN" target="_blank" style="margin-right: 5px"><i class="fa-solid fa-book"></i> Scholar</a>
                </p>
    """
    footer = """
            <div class="col-sm-12" style="">
                <h4>Homepage Template</h4>
                <p>
                    This homepage is adapted from the open-source
                    <a href="https://github.com/m-niemeyer/m-niemeyer.github.io" target="_blank">m-niemeyer/m-niemeyer.github.io</a>
                    academic homepage template.
                </p>
            </div>
    """
    return name, bio_text, footer

def get_author_dict():
    return {
        'Ying-Cong Chen': 'https://www.hkust-gz.edu.cn/',
        'Qichun Yang': 'https://www.hkust-gz.edu.cn/',
    }

def generate_person_html(persons, connection=", ", make_bold=True, make_bold_name='Minyang Li', add_links=True):
    links = get_author_dict() if add_links else {}
    s = ""
    for p in persons:
        string_part_i = ""
        for name_part_i in p.get_part('first') + p.get_part('last'): 
            if string_part_i != "":
                string_part_i += " "
            string_part_i += name_part_i
        if string_part_i in links.keys():
            string_part_i = f'<a href="{links[string_part_i]}" target="_blank">{string_part_i}</a>'
        if make_bold and string_part_i == make_bold_name:
            string_part_i = f'<span style="font-weight: bold";>{make_bold_name}</span>'
        if p != persons[-1]:
            string_part_i += connection
        s += string_part_i
    return s

def get_paper_entry(entry_key, entry):
    s = """<div style="margin-bottom: 3em;"> <div class="row"><div class="col-sm-3">"""
    s += f"""<img src="{entry.fields['img']}" class="img-fluid img-thumbnail" alt="Project image">"""
    s += """</div><div class="col-sm-9">"""

    if 'html' in entry.fields.keys() and entry.fields['html'] != '#':
        title = f"""<a href="{entry.fields['html']}" target="_blank">{entry.fields['title']}</a>"""
    else:
        title = entry.fields['title']

    if 'award' in entry.fields.keys():
        s += f"""{title} <span style="color: red;">({entry.fields['award']})</span><br>"""
    else:
        s += f"""{title} <br>"""

    s += f"""{generate_person_html(entry.persons['author'])} <br>"""
    s += f"""<span style="font-style: italic;">{entry.fields['booktitle']}</span>, {entry.fields['year']} <br>"""

    artefacts = {'html': 'Project Page', 'pdf': 'Paper', 'supp': 'Supplemental', 'video': 'Video', 'poster': 'Poster', 'code': 'Code'}
    i = 0
    for (k, v) in artefacts.items():
        if k in entry.fields.keys():
            if k == 'html' and entry.fields[k] == '#':
                continue
            if i > 0:
                s += ' / '
            s += f"""<a href="{entry.fields[k]}" target="_blank">{v}</a>"""
            i += 1

    cite = "<pre><code>@InProceedings{" + f"{entry_key}, \n"
    cite += "\tauthor = {" + f"{generate_person_html(entry.persons['author'], make_bold=False, add_links=False, connection=' and ')}" + "}, \n"
    for entr in ['title', 'booktitle', 'year']:
        cite += f"\t{entr} = " + "{" + f"{entry.fields[entr]}" + "}, \n"
    cite += """}</pre></code>"""
    s += " /" + f"""<button class="btn btn-link" type="button" data-toggle="collapse" data-target="#collapse{entry_key}" aria-expanded="false" aria-controls="collapseExample" style="margin-left: -6px; margin-top: -2px;">Expand bibtex</button><div class="collapse" id="collapse{entry_key}"><div class="card card-body">{cite}</div></div>"""
    s += """ </div> </div> </div>"""
    return s

def get_talk_entry(entry_key, entry):
    s = """<div style="margin-bottom: 3em;"> <div class="row"><div class="col-sm-3">"""
    s += f"""<img src="{entry.fields['img']}" class="img-fluid img-thumbnail" alt="Project image">"""
    s += """</div><div class="col-sm-9">"""
    s += f"""{entry.fields['title']}<br>"""
    s += f"""<span style="font-style: italic;">{entry.fields['booktitle']}</span>, {entry.fields['year']} <br>"""

    artefacts = {'slides': 'Slides', 'video': 'Recording'}
    i = 0
    for (k, v) in artefacts.items():
        if k in entry.fields.keys():
            if i > 0:
                s += ' / '
            s += f"""<a href="{entry.fields[k]}" target="_blank">{v}</a>"""
            i += 1
        else:
            print(f'[{entry_key}] Warning: Field {k} missing!')
    s += """ </div> </div> </div>"""
    return s

def get_publications_html():
    publications = [
        {
            'title': 'DriftWAM: Faster World-Action Models via Action-Aware Video Drifting',
            'authors': '<span style="font-weight: bold;">Minyang Li</span>, Siyu Xu, Yunke Wang, Ying-Cong Chen, Chang Xu, and Daochang Liu',
            'venue': 'arXiv preprint',
            'year': '2026',
            'img': 'assets/img/publications/driftwam-method.webp',
            'arxiv': 'https://arxiv.org/abs/2611.33797',
        },
        {
            'title': 'RectifiedHR: Enable Efficient High-Resolution Synthesis via Energy Rectification',
            'authors': 'Zhen Yang*, Guibao Shen*, <span style="font-weight: bold;">Minyang Li*</span>, Liang Hou, Mushui Liu, Luozhou Wang, Xin Tao, and Ying-Cong Chen',
            'venue': 'CVPR Findings',
            'year': '2026',
            'img': 'assets/img/publications/Screenshot 2026-06-08 at 11.38.04.png',
            'pdf': 'https://openaccess.thecvf.com/content/CVPR2026F/papers/Yang_RectifiedHR_Enable_Efficient_High-Resolution_Synthesis_via_Energy_Rectification_CVPRF_2026_paper.pdf',
        },
        {
            'title': 'Future Climate Change Increases Streamflow and Risks of Hydrological Hazards in the Pearl River Basin',
            'authors': 'Haoyuan Yu, Qichun Yang, Liuqian Yu, Xia Li, <span style="font-weight: bold;">Minyang Li</span>, and Yingxian Yang',
            'venue': 'Water',
            'year': '2026',
            'img': 'assets/img/publications/Screenshot 2026-06-08 at 11.38.22.png',
            'pdf': 'https://sciprofiles.com/publication/view/d60a42132a66345cf41ba02e72aa2119',
        },
    ]
    entries = []
    for paper in publications:
        link_url = paper.get('arxiv') or paper['pdf']
        link_label = 'arXiv' if paper.get('arxiv') else 'PDF'
        entries.append(f"""
          <li>
            <div class="row publication-entry">
              <div class="col-sm-3 abbr">
                <img class="preview img-fluid rounded" src="{paper['img']}" alt="Overview of {paper['title']}" loading="lazy">
              </div>
              <div class="col-sm-9">
                <div class="title">{paper['title']}</div>
                <div class="author">{paper['authors']}</div>
                <div class="periodical"><em>{paper['venue']}</em>, {paper['year']}</div>
                <div class="links"><a class="btn btn-sm z-depth-0" href="{link_url}" target="_blank" rel="noopener noreferrer">{link_label}</a></div>
              </div>
            </div>
          </li>""")
    return '<div class="publications"><ol class="bibliography">' + ''.join(entries) + '</ol></div>'


def get_talks_html():
    return ""

def get_education_html():
    return """
        <div style="margin-bottom: 2em;">
            <span style="font-weight: bold;">The Hong Kong University of Science and Technology (Guangzhou)</span>
            <span style="float: right;">Sep. 2023 - Jun. 2027 (expected)</span><br>
            B.E. in Artificial Intelligence.
        </div>
        <div style="margin-bottom: 2em;">
            <span style="font-weight: bold;">National University of Singapore</span>
            <span style="float: right;">Jun. 2026 - Jul. 2026</span><br>
            Exchange student.
        </div>
    """

def get_research_html():
    return """
        <div style="margin-bottom: 2em;">
            <span style="font-weight: bold;">Remote Research Intern</span>
            <span style="float: right;">Aug. 2026 - Present</span><br>
            Supervisor: <a href="https://finspire13.github.io/" target="_blank" rel="noopener noreferrer">Dr. Daochang Liu</a><br>
            The University of Western Australia
        </div>
        <div style="margin-bottom: 2em;">
            <span style="font-weight: bold;">AI Researcher (Algorithm Intern)</span>
            <span style="float: right;">Mar. 2026 - Aug. 2026</span><br>
            Mentor: <a href="https://scholar.google.com/citations?user=xgQxn1MAAAAJ&amp;hl=zh-CN" target="_blank" rel="noopener noreferrer">Dr. Tianyi Zhang</a><br>
            <a href="https://knowinai.com/" target="_blank">Knowin AI</a>, Nanshan, Shenzhen, China
        </div>
    """

def get_projects_html():
    return """
        <div style="margin-bottom: 2em;">
            <span style="font-weight: bold;">Multi-Object Image Editing</span><br>
            <span style="font-style: italic;">Independent, Course Project in Deep Learning</span><br>
            Proposed VGFE, an inversion-free flow-based image editing framework that uses VQA-guided editing strength search to automatically select optimal edit strength while reducing computational overhead.
            Extended the method to multi-object editing by designing a reassembly and re-editing pipeline tailored for inversion-free diffusion/flow models.
            (<a href="https://drive.google.com/file/d/1i1UlNpWH-OpHx7uIAk3uxUgMi0ek5Ehb/view?usp=sharing" target="_blank">Report</a>)
        </div>
        <div style="margin-bottom: 2em;">
            <span style="font-weight: bold;">Skeleton-Adhered Style Transfer for Chinese Characters</span><br>
            <span style="font-style: italic;">Collaborator: Jian Yang, Course Project in CompTec for Sketch-based Creativity</span><br>
            Developed CalliGen, a sketch-based Chinese calligraphy generation system that transforms rough handwritten skeletons into stylized calligraphic characters while preserving users' structural intent.
            Designed an efficient pipeline to construct a large-scale paired dataset of Chinese character images and skeletons for training.
            Co-designed an interactive prototype supporting sketch editing, style selection, and real-time generation.
            (<a href="https://drive.google.com/file/d/18R5_xT_vy4KYV7v_KD1ehNGC0PfeRrCm/view?usp=sharing" target="_blank">Report</a>)
            (<a href="https://github.com/MinyangLi/CalliGen" target="_blank">Code</a>)
            (<a href="https://drive.google.com/file/d/1iQRfb1LKmFFCS4X1nILYP2oTv_eOPs8E/view?usp=sharing" target="_blank">Demo video</a>)
        </div>
        <div style="margin-bottom: 2em;">
            <span style="font-weight: bold;">Fact-Aware Consistency Scoring for Model-Generated Answers</span><br>
            <span style="font-style: italic;">Collaborator: <a href="https://cozy000000.github.io/" target="_blank">Zhiyi Chen</a>, Zhiling Li, Course Project in Intro2NLP</span><br>
            To address the limitations of global embedding similarity in detecting entity, date, number, and span-level errors, we proposed FS-BGE, a BGE-M3 ColBERT-based similarity score with factual token reweighting and answer-span mismatch penalties, and I further explored bidirectional NLI-based entailment scoring and scoring in hyperbolic space.
            (<a href="https://drive.google.com/file/d/1FaRJxWKnEG81mTCiP8CgtOgxh89Ikwip/view?usp=sharing" target="_blank">Report</a>)
            (<a href="https://github.com/MinyangLi/nlp_project" target="_blank">Code</a>)
        </div>
    """

def get_index_html():
    import re
    from datetime import date
    name, bio_text, _ = get_personal_data()
    bio_text = re.sub(r'<i\b[^>]*>.*?</i>', '', bio_text)
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Minyang Li — undergraduate in Artificial Intelligence at HKUST(GZ). Research, publications, education, and experience.">
  <meta name="theme-color" content="#ffffff">
  <meta property="og:title" content="Minyang Li">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://minyangli.github.io/">
  <meta property="og:description" content="Research, publications, education, and experience.">
  <meta property="og:image" content="https://minyangli.github.io/assets/img/profile.png">
  <title>Minyang Li</title>
  <link rel="canonical" href="https://minyangli.github.io/">
  <link rel="icon" href="assets/favicon.ico">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/bootstrap.min.css">
  <link rel="stylesheet" href="assets/css/mdb.min.css">
  <link rel="stylesheet" href="assets/css/al-folio.css">
  <link rel="stylesheet" href="assets/css/site.css">
  <script>try{{document.documentElement.dataset.theme=localStorage.getItem('homepage-theme')||'light';}}catch(e){{}}</script>
  <script src="assets/js/site.js" defer></script>
</head>
<body class="fixed-top-nav sticky-bottom-footer">
  <a class="skip-link" href="#main">Skip to content</a>
  <header>
    <nav id="navbar" class="navbar navbar-light navbar-expand fixed-top" aria-label="Main navigation">
      <div class="container">
        <a class="navbar-brand title font-weight-lighter" href="#about"><span class="font-weight-bold">{name[0]}</span> {name[1]}</a>
        <ul class="navbar-nav ml-auto flex-nowrap">
          <li class="nav-item active"><a class="nav-link" href="#about" aria-current="location">About</a></li>
          <li class="nav-item"><a class="nav-link" href="#publications">Publications</a></li>
          <li class="theme-item"><button id="theme-toggle" type="button" aria-label="Switch to dark theme" title="Switch theme">
            <svg class="theme-moon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.9 13.1A9 9 0 0 1 10.9 3.1 9 9 0 1 0 20.9 13.1Z"/></svg>
            <svg class="theme-sun" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/></svg>
          </button></li>
        </ul>
      </div>
    </nav>
  </header>
  <main id="main" class="container mt-5" tabindex="-1">
    <div class="post">
      <section id="about" aria-labelledby="name-heading">
        <header class="post-header">
          <h1 class="post-title" id="name-heading"><span class="font-weight-bold">{name[0]}</span> {name[1]}</h1>
          <p class="desc">Artificial Intelligence · HKUST(GZ)</p>
        </header>
        <div class="profile float-right">
          <img src="assets/img/profile.png" alt="Minyang Li's profile image" class="img-fluid z-depth-1 rounded" width="1254" height="1254" fetchpriority="high">
        </div>
        <div class="clearfix about-copy">{bio_text}</div>
      </section>
      <section id="education" class="homepage-section education" aria-labelledby="education-heading">
        <h2 id="education-heading">Education</h2>
        {get_education_html()}
      </section>
      <section id="publications" class="homepage-section" aria-labelledby="publications-heading">
        <h2 id="publications-heading">Publications</h2>
        {get_publications_html()}
      </section>
      <section id="experience" class="homepage-section experience" aria-labelledby="experience-heading">
        <h2 id="experience-heading">Research &amp; Internship Experience</h2>
        {get_research_html()}
      </section>
    </div>
  </main>
  <footer class="sticky-bottom">
    <div class="container">© {date.today().year} Minyang Li. Based on <a href="https://github.com/alshedivat/al-folio" target="_blank" rel="noopener noreferrer">al-folio</a>.</div>
  </footer>
</body>
</html>
"""



def write_index_html(filename='index.html'):
    s = '\n'.join(line.rstrip() for line in get_index_html().splitlines()) + '\n'
    with open(filename, 'w') as f:
        f.write(s)
    print(f'Written index content to {filename}.')

if __name__ == '__main__':
    write_index_html('index.html')
