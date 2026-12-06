"""Single source of truth for the site's content.

Edit this file, then run `python3 tools/build.py` to regenerate the HTML.
Strings marked "html" may contain inline markup (<strong>, <em>, <a>).
"""

SITE_URL = "https://shyandram.dev/"
NAME = "Shyang-En Weng"
NAME_ZH = "翁祥恩"
SCHOLAR = "https://scholar.google.com/citations?user=DBBIjHsAAAAJ"
ORCID = "https://orcid.org/0000-0002-4663-7846"
ORCID_ID = "0000-0002-4663-7846"
GITHUB = "https://github.com/Shyandram"
LINKEDIN = "https://www.linkedin.com/in/Shyandram/"
MEDIUM = "https://medium.com/@shyangen104"
EMAIL = "shyangen104@gmail.com"
CV_URL = "https://drive.google.com/file/d/1rs0FKCtK_leqRvLHzdSkleJ6Lxe3RcTZ/view"
BLOG = "https://blog.shyandram.dev/zh-tw/"
SLIDES_URL = "https://drive.google.com/file/d/1j0LcNTCM60v78FmR7VG5Dv24tpJnl4ON/view"

# ----------------------------------------------------------------------------
# Home page
# ----------------------------------------------------------------------------
HOME_ABOUT = (
    "I’m a PhD candidate in Computer Science and Engineering at National Yang Ming Chiao Tung University (NYCU). "
    "Before joining NYCU, I completed a dual master’s program at the University of Wisconsin–Milwaukee and "
    "Chung Yuan Christian University.",
    "My background is in electronic engineering, image processing, and pattern recognition. I work on computer "
    "vision and deep learning, with experience in image restoration, object detection, and deploying "
    "lightweight models on edge devices.",
)

HOME_ACADEMIC_TIMELINE = (
    (
        "2025–present",
        "PhD candidate and research assistant",
        "National Yang Ming Chiao Tung University · Applied Computing and Multimedia Lab",
        "I’m pursuing a PhD in Computer Science and Engineering and work part-time as a research assistant "
        "under Prof. Ching-Chun Huang. My work at the ACM Lab focuses on computer vision and image restoration, "
        "including real-world super-resolution.",
    ),
    (
        "2022–2024",
        "Dual master’s degrees and research assistantship",
        "University of Wisconsin–Milwaukee · Chung Yuan Christian University",
        "I earned an MS in Engineering at UW–Milwaukee and an MS in Electronic Engineering at CYCU. "
        "At CYCU’s MuCAT Lab, I worked on lightweight image enhancement, dynamic exposure correction, "
        "and edge deployment under Prof. Shaou-Gang Miaou. I also mentored undergraduate engineering design projects.",
    ),
    (
        "2017–2022",
        "Electronic engineering and teaching",
        "Chung Yuan Christian University",
        "I earned a BS in Electronic Engineering and completed a cross-disciplinary certificate in Intelligent Robotics. "
        "I was a teaching assistant for Modern Physics and worked on a student research project applying deep learning "
        "to mask detection.",
    ),
)

ABOUT = (
    "I’m a PhD candidate in Computer Science and Engineering at National Yang Ming Chiao Tung University (NYCU) "
    "and a research assistant in the Applied Computing and Multimedia Lab. My background is in image processing, "
    "pattern recognition, and deep learning, with research experience in image restoration and object detection.",
    "I earned my bachelor’s degree in Electronic Engineering at Chung Yuan Christian University (CYCU). "
    "Through a dual degree program, I went on to earn an MS in Engineering from the University of "
    "Wisconsin–Milwaukee, with a concentration in electrical and computer engineering, and an MS in "
    "Electronic Engineering from CYCU.",
    "Before joining NYCU, I worked as a research assistant at CYCU’s MuCAT Lab on image enhancement and edge "
    "deployment. I also mentored undergraduate design projects and served as a teaching assistant for Modern Physics. "
    "I review for journals in image and signal processing.",
)

# Each research direction is connected to an example from a public project.
RESEARCH_DIRECTIONS = (
    ("Efficient restoration",
     "How much does a network need to learn when we already know something about the imaging problem? "
     "For low-light enhancement, channel and gamma priors let a compact model focus on correcting illumination.",
     "Compact enhancement", "projects/lightweight-enhancement.html#cpga-net"),
    ("Degradation modeling",
     "Real-world inputs rarely come with a known degradation model. OD-CLIP uses textual descriptions with "
     "ordered severity to learn a continuous representation that can guide blind super-resolution.",
     "Degradation representations", "projects/diffusion-sr.html#ordinal-degradation"),
    ("Controllable restoration",
     "A low-resolution input can admit several plausible high-resolution outputs. In one-step diffusion, "
     "a steering parameter lets us vary the trade-off between fidelity to the observation and generated detail.",
     "Controllable one-step restoration", "projects/diffusion-sr.html#one-step"),
)

# Curated public research methods and their project sections.
FEATURED_RESEARCH = (
    ("lightweight-enhancement", "Using image priors to brighten low-light images with less computation.",
     (("Compact model", "cpga-net"), ("Scalable model", "cpga-net-plus"))),
    ("diffusion-sr", "Recovering fine detail from images with unknown degradations.",
     (("Degradation modeling", "ordinal-degradation"), ("One-step method", "one-step"))),
)

# Task previews are crops of the site's public exposure illustrations.
LOW_LIGHT_TASK_PREVIEW = (
    ("Underexposed", "images/Lightweight Image Enhancement/task-underexposed.webp", "A house and patio in shadow"),
    ("Brighter exposure", "images/Lightweight Image Enhancement/task-brighter.webp", "The same house and patio at a higher exposure"),
)
EXPOSURE_RANGE_TASK_PREVIEW = (
    ("Night scene", "images/Dynamic Illuminance Enhancement/task-night.webp", "A road lit by headlights and streetlights at night"),
    ("Bright daylight", "images/Dynamic Illuminance Enhancement/task-daylight.webp", "A road under bright daytime light"),
)

# Figures already published on the site. Keep the unaltered architecture image
# and its paper reference together wherever it is displayed as evidence.
CPGA_FIGURE = (
    "images/Lightweight Image Enhancement/CPGAnet.webp", "CPGA-Net architecture",
    "https://arxiv.org/html/2402.18147v2#S3",
)
CPGA_PLUS_FIGURE = (
    "images/Lightweight Image Enhancement/CPGAnet+.webp", "CPGA-Net+ architecture",
    "https://arxiv.org/html/2409.05274v4#S3",
)
CPGA_EVALUATION = {
    "source": "https://arxiv.org/html/2402.18147v2#S4",
    "caption": "CPGA-Net variants on LOLv1. Image quality from Table 1 and complexity from Table 2.",
    "columns": ("Model", "PSNR (dB) ↑", "Parameters", "FLOPs ↓"),
    "rows": (
        ("CPGA-Net", "20.94", "25,000", "6.03 G"),
        ("CPGA-Net (DGF)", "20.31", "18,000", "1.10 G"),
    ),
    "note": "FLOPs use a 600 × 400 RGB input. The two variants are reported under the same paper’s evaluation protocol.",
}

# The two steering settings for the same IDaS-SR model reported in Table 2.
IDAS_STEERING_EVALUATION = {
    "source": "https://arxiv.org/html/2604.24136v3#S4",
    "caption": "DRealSR · IDaS-SR steering settings",
    "columns": ("Steering", "LPIPS ↓", "CLIPIQA ↑"),
    "rows": (("s = 0", "0.285", "0.689"), ("s = 0.6", "0.329", "0.746")),
    "note": "Table 2 reports that the default steering setting improves CLIPIQA on DRealSR while increasing LPIPS.",
}
IDAS_COMPARISON_FIGURE_URL = "https://arxiv.org/html/2604.24136v3/experiments1-Visualization2_compressed.png"
SR_DEMO_IMAGES = ("images/Diffusion SR/demo-lq.webp", "images/Diffusion SR/demo-hq.webp")

EDUCATION = [
    {
        "date": "Feb 2025 - Present",
        "org": "National Yang Ming Chiao Tung University (NYCU)",
        "role": "Doctor of Philosophy in Computer Science and Engineering",
        "lines": ["ACM Lab (Applied Computing and Multimedia Lab). Focus on Computer Vision and Deep Learning."],
        "courses": [],
    },
    {
        "date": "Sep 2023 - May 2024",
        "org": "University of Wisconsin-Milwaukee (UWM)",
        "role": "Master of Science in Engineering (Dual Master's Degree Program)",
        "lines": ["Electrical and Computer Engineering Concentration"],
        "gpa": "3.833",
        "courses": [
            ("Signal Processing", "Digital Signal Processing, Communication Systems"),
            ("Machine Learning and Application",
             "Advanced Machine Learning, Natural Language Processing, Image Processing"),
        ],
    },
    {
        "date": "Sep 2022 - May 2024",
        "org": "Chung Yuan Christian University (CYCU)",
        "role": "Master of Science in Electronic Engineering (Dual Master's Degree Program)",
        "lines": ["Institute of Computer Science and Engineering"],
        "gpa": "4.000",
        "courses": [
            ("Pattern Recognition and Machine Learning",
             "Pattern Recognition, Optimization theory and applications, Advanced Digital Image Processing"),
            ("Application Design", "Android Application Design"),
        ],
    },
    {
        "date": "Sep 2017 - Jun 2022",
        "org": "Chung Yuan Christian University (CYCU)",
        "role": "Bachelor of Science in Electronic Engineering",
        "lines": ["Department of Electrical Engineering"],
        "gpa": "3.878 (161 total credits)",
        "extra": "Certificate of Cross-Disciplinary Program: Intelligent Robotics",
        "courses": [
            ("Computer Vision and Pattern Recognition",
             "Digital Image Processing, Pattern Recognition and Machine Learning"),
            ("Signals and Systems", "Information Theory, Communication System"),
            ("Semiconductor Manufacturing and IC Circuit Design",
             "Modern Physics, Semiconductor Physics, Semiconductor Technology Seminar; "
             "VLSI Testing, Computer-Aided Analog Circuit Design, Analysis, and Simulations"),
            ("Miscellaneous Subjects", "Robotics, Computer Networks, Programming and Algorithms"),
        ],
    },
]

EXPERIENCE = [
    {
        "date": "Feb 2025 - Present",
        "title": "Research Assistant (Part-time)",
        "org": "ACM Lab, National Yang Ming Chiao Tung University",
        "advisor": "Advisor: Prof. Ching-Chun Huang",
        "paras": [
            "Collaborating on a MediaTek industry-academic cooperation project, focusing on Super-Resolution, "
            "Diffusion Models, and Image Restoration.",
            "Assisted the proposal writing of NSTC Research Project and ITRI industry-academic cooperation project.",
        ],
        "bullets": [],
    },
    {
        "date": "2025 - Present",
        "title": "Peer Reviewer",
        "org": "Academic journals in image and signal processing",
        "paras": [
            "Reviewer for IEEE Transactions on Image Processing, IEEE Transactions on Circuits and Systems for "
            "Video Technology, Digital Signal Processing, Scientific Reports and other journals. "
            "Full list on the research page.",
        ],
        "bullets": [],
    },
    {
        "date": "Jan 2024 - Jul 2024",
        "title": "Research Assistant (Part-time)",
        "org": "MuCAT Lab, Chung Yuan Christian University (CYCU), Taiwan",
        "advisor": "Advisor: Prof. Shaou-Gang Miaou",
        "paras": [
            "Participated in a NSTC Research Project, focusing on Dynamic Illumination Adjustment and "
            "Super-Resolution.",
        ],
        "bullets": [
            "Guided an Engineering Design Project with undergraduate students.",
            "An undergraduate student was awarded the NSTC College Student Research Scholarship.",
            "Assisted the proposal writing of NSTC Research Project.",
            "Published works in Academic Journals and Conferences (SIVP, ICCE-TW, CVGIP).",
        ],
    },
    {
        "date": "Oct 2022 - Aug 2023",
        "title": "Research Assistant (Part-time)",
        "org": "MuCAT Lab, Chung Yuan Christian University (CYCU), Taiwan",
        "advisor": "Advisor: Prof. Shaou-Gang Miaou",
        "paras": [
            "Participated in a NSTC Research Project, focusing on Image Enhancement and Restoration, "
            "Lightweight AI for Edge Devices, and Industry Application of Computer Vision.",
        ],
        "bullets": [
            "Guided 3 Engineering Design Projects with undergraduate students.",
            "An undergraduate student was awarded the NSTC College Student Research Scholarship.",
            "Research contributed to subsequent journal and conference publications (IJPRAI, IS3C, CVGIP, ICASI).",
        ],
    },
    {
        "date": "Sep 2021 - Jan 2022",
        "title": "Teaching Assistant (Part-time)",
        "org": "Department of Electronic Engineering, Chung Yuan Christian University (CYCU), Taiwan",
        "advisor": "Instructor: Prof. Hui-Kai Zeng",
        "paras": ["Course: Modern Physics"],
        "bullets": [],
    },
    {
        "date": "Sep 2018 - Jun 2022",
        "title": "Student Senator",
        "org": "Department of Electronic Engineering Student Council, CYCU",
        "paras": ["Served as a Senator (議代) for the Department Student Council for 4 years."],
        "bullets": [],
    },
    {
        "date": "May 2019",
        "title": "Section Leader of Equipment Group",
        "org": "Activity of Host/Sponsor: Free Mother's Day Card",
        "paras": ["Certificate of the CYCU Holistic Education"],
        "bullets": [],
    },
]

AWARDS = [
    ("Jun 2023", "Best Conference Papers Award",
     "2023 IEEE International Symposium on Computer, Consumer and Control (IS3C2023)",
     "Paper: Reducing Computational Requirements of Image Dehazing Using Super-Resolution Networks"),
    ("Jun 2022", "CYCU Student Research Creativity Award",
     "Project: Mask Wearing Detection Based on Deep Learning Networks", ""),
    ("May 2022", "Certificate of Participation", "Taiwan AI EXPO AI Junior Award 2022",
     "Project: AI Home Assistant – Interactive Stereoscopic Visual Virtual Voice Assistant"),
    ("2021 - 2022", "Certificate of Excellence", "Department of Electronic Engineering, CYCU",
     "書卷獎, Awarded for semesters 109-2 and 110-1."),
    ("Dec 2021", "Silver Medal",
     "Third AI & Big Data Creative Competition, Chung Yuan Christian University",
     "Project: Deep Learning-Based System for Assessing Learning Effectiveness"),
    ("Jan 2021", "Certificate of Participation", "Full Custom IC Design Training Program",
     "Department of Electronic Engineering, Chung Yuan Christian University"),
]

# ----------------------------------------------------------------------------
# Publications. `project` links the publication to its corresponding project or topic.
# Use `project_section` when a particular section discusses the work.
# `selected` puts a publication on the home page.
# type: journal | conference | preprint | thesis
# ----------------------------------------------------------------------------
PUBLICATIONS = [
    {
        "project": "diffusion-sr", "project_section": "one-step",
        "id": "osdiff-2026", "year": 2026, "type": "preprint", "selected": True,
        "title": "Bridging Restoration and Generation in One-step Diffusion for Real-World Image Super-Resolution",
        "authors": "Shyang-En Weng, Yi-Cheng Liao, Yu-Syuan Xu, Chia-Hung Yuan, Wei-Chen Chiu, Ching-Chun Huang",
        "venue": "arXiv preprint", "date": "27 Apr 2026", "arxiv_revised": "2026-08-24",
        "links": [("arXiv:2604.24136v3", "https://arxiv.org/abs/2604.24136v3")],
    },
    {
        "id": "ntire-2026", "year": 2026, "type": "preprint", "selected": False,
        "project": "diffusion-sr", "project_section": "mobile-sr-benchmark",
        "title": "The First Challenge on Mobile Real-World Image Super-Resolution at NTIRE 2026: "
                 "Benchmark Results and Method Overview",
        "authors": "Jiatong Li and 93 other authors, including Shyang-En Weng",
        "venue": "arXiv preprint", "date": "19 Apr 2026",
        "links": [("arXiv:2604.17306v1", "https://arxiv.org/abs/2604.17306v1")],
    },
    {
        "project": "diffusion-sr", "project_section": "ordinal-degradation",
        "id": "zephir-2025", "year": 2025, "type": "preprint", "selected": False,
        "title": "Learning Ordinal Degradation Representations with Textual Priors for Diffusion-Based "
                 "Blind Image Super-Resolution",
        "authors": "Yi-Cheng Liao, Shyang-En Weng, Yu-Syuan Xu, Chia-Hung Yuan, Wei-Chen Chiu, Ching-Chun Huang",
        "venue": "arXiv preprint", "date": "11 Dec 2025", "arxiv_revised": "2026-08-06",
        "links": [("arXiv:2512.10340v2", "https://arxiv.org/abs/2512.10340v2")],
    },
    {
        "project": "lightweight-enhancement", "project_section": "cpga-net",
        "id": "ijprai-2025", "year": 2025, "type": "journal", "selected": True,
        "title": "A lightweight low-light image enhancement network via channel prior and gamma correction",
        "authors": "Shyang-En Weng, Shaou-Gang Miaou, Ricky Christanto",
        "venue": "International Journal of Pattern Recognition and Artificial Intelligence (IJPRAI), vol. 39, no. 12",
        "date": "2025",
        "links": [("DOI: 10.1142/S0218001425540138", "https://www.worldscientific.com/doi/full/10.1142/S0218001425540138"),
                  ("arXiv:2402.18147v2", "https://arxiv.org/abs/2402.18147v2")],
    },
    {
        "id": "jit-2025", "year": 2025, "type": "journal", "selected": False,
        "project": "mask-detection", "project_section": "techniques",
        "title": "An Integrated Approach to Mask Wearing Classification and Crowd Counting in Public Spaces "
                 "Using YOLOv5s and Deep SORT",
        "authors": "Shyang-En Weng, Ying-Cheng Lin, Ming-Yao Liang, Shaou-Gang Miaou",
        "venue": "Journal of Internet Technology, vol. 26, no. 4, pp. 423-434", "date": "Jul 2025",
        "links": [("JIT article", "https://jit.ndhu.edu.tw/article/view/3181"),
                  ("PDF", "https://drive.google.com/file/d/1aH6K4oJzWHm3O7tRLdsa136o_wgOWKWs/view?usp=sharing")],
    },
    {
        "id": "cpganet-plus-2024", "year": 2024, "type": "preprint", "selected": True,
        "project": "lightweight-enhancement", "project_section": "cpga-net-plus",
        "title": "Rethinking Theoretical Illumination for Efficient Low-Light Image Enhancement",
        "authors": "Shyang-En Weng, Cheng-Yen Hsiao, Li-Wei Lu, Yu-Shen Huang, Tzu-Han Chen, Shaou-Gang Miaou, "
                   "Ricky Christanto",
        "venue": "arXiv preprint", "date": "9 Sep 2024", "arxiv_revised": "2025-08-09",
        "links": [("arXiv:2409.05274v4", "https://arxiv.org/abs/2409.05274v4"),
                  ("Code", "https://github.com/Shyandram/CPGA-Net_Plus")],
    },
    {
        "id": "sivp-2024", "year": 2024, "type": "journal", "selected": False,
        "project": "dynamic-illuminance", "project_section": "cpga-dia",
        "title": "Dynamic Illuminance Adjustment for Simultaneous Exposure Correction and Low-Light Image Enhancement",
        "authors": "Shyang-En Weng, Chang-Pin Hsu, Cheng-Yen Hsiao, Ricky Christanto, Shaou-Gang Miaou",
        "venue": "Signal, Image and Video Processing", "date": "Sep 2024",
        "links": [("DOI: 10.1007/s11760-024-03519-0", "https://doi.org/10.1007/s11760-024-03519-0")],
    },
    {
        "id": "cvgip-2024", "year": 2024, "type": "conference", "selected": False,
        "project": "dynamic-illuminance", "project_section": "sgie",
        "title": "Scene-Guided Image Enhancement through Gamma Correction Prior and Transfer Learning "
                 "for Varied Illumination Environments",
        "authors": "Shyang-En Weng, Cheng-Yen Hsiao, Chang-Pin Hsu, Shaou-Gang Miaou",
        "venue": "CVGIP 2024, Hualien, Taiwan", "date": "Aug 2024",
        "links": [("PDF", "https://drive.google.com/file/d/12UQGOyMK4EBdCErrsk_W5JYVBN7L8OD8/view?usp=sharing")],
    },
    {
        "id": "icce-2024", "year": 2024, "type": "conference", "selected": False,
        "project": "lightweight-enhancement", "project_section": "driving",
        "title": "Exposure Correction in Driving Scenes Using the Atmospheric Scattering Model",
        "authors": "Shyang-En Weng, Shaou-Gang Miaou, Ricky Christanto, Chang-Pin Hsu",
        "venue": "IEEE ICCE-TW 2024, Taichung, Taiwan", "date": "2024",
        "links": [("DOI: 10.1109/ICCE-TW55602.2024.10674535", "https://ieeexplore.ieee.org/document/10674535/")],
    },
    {
        "id": "is3c-2023", "year": 2023, "type": "conference", "selected": False,
        "project": "dehazing-sr", "project_section": "efficient",
        "award": "Best Paper Award",
        "title": "Reducing Computational Requirements of Image Dehazing Using Super-Resolution Networks",
        "authors": "Shyang-En Weng, Yan-Gu Ye, Ying-Cheng Lin, Shaou-Gang Miaou",
        "venue": "IEEE IS3C 2023, Taichung, Taiwan", "date": "2023",
        "links": [("DOI: 10.1109/IS3C55602.2023.10219494", "https://ieeexplore.ieee.org/document/10219494")],
    },
    {
        "id": "icasi-2023", "year": 2023, "type": "conference", "selected": False,
        "project": "dehazing-sr", "project_section": "depth",
        "title": "Using Stereo Depth Estimation Network and LiDAR-Assisted Camera for Dehazing",
        "authors": "Shih-Li Lu, Shaou-Gang Miaou, Shyang-En Weng, Ying-Cheng Lin",
        "venue": "2023 9th IEEE International Conference on Applied System Innovation (ICASI2023), Chiba, Japan",
        "date": "2023",
        "links": [("DOI: 10.1109/ICASI57738.2023.10179550", "https://ieeexplore.ieee.org/document/10179550")],
    },
    {
        "id": "cvgip-2023", "year": 2023, "type": "conference", "selected": False,
        "project": "hairstyle-recommendation", "project_section": "techniques",
        "title": "Improving Hair Design Efficiency and Customer Satisfaction: A Hairstyle Recommendation System "
                 "with Advanced Face Analysis, Face Swapping, and Hair Dyeing Techniques",
        "authors": "Shyang-En Weng, Yen-Cheng Chen, Chia-Hung Li, Shaou-Gang Miaou",
        "venue": "CVGIP 2023, Taiwan", "date": "Aug 2023",
        "links": [("PDF", "https://drive.google.com/file/d/1m5GMriR5bY0f0rRyLAGze6_Gpg2QH2Yc/view?usp=sharing")],
    },
    {
        "id": "ssrn-2023", "year": 2023, "type": "preprint", "selected": False,
        "project": "weather-generation", "project_section": "techniques",
        "title": "A Non-Adversarial and End-to-End Deep Learning Generative Network for Generating Diverse "
                 "Weather Images",
        "authors": "Shyang-En Weng, Shaou-Gang Miaou",
        "venue": "SSRN preprint", "date": "Jan 2023",
        "links": [("SSRN: 4591716", "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4591716")],
    },
    {
        "id": "thesis-2024", "year": 2024, "type": "thesis", "selected": False,
        "project": "weather-generation", "project_section": "overview",
        "title": "Weather Image Generation (DGNDW)",
        "authors": "Shyang-En Weng",
        "venue": "Master's Thesis, CYCU", "date": "2024",
        "links": [("Thesis", "https://hdl.handle.net/11296/xjgq5j")],
    },
]

# Peer review: journals reviewed for, from the public peer-review section of the ORCID record
# (journal names and years only; no manuscript information). (journal, year, number of reviews)
REVIEWING = [
    ("IEEE Transactions on Image Processing", 2026, 1),
    ("IEEE Transactions on Circuits and Systems for Video Technology", 2026, 1),
    ("Digital Signal Processing", 2026, 2),
    ("Scientific Reports", 2026, 1),
    ("Discover Electronics", 2026, 1),
    ("Journal of King Saud University - Computer and Information Sciences", 2026, 1),
    ("The Imaging Science Journal", 2025, 1),
]

# Public academic tools shown on the Research page.
SIDE_PROJECTS = [
    {
        "name": "Conf DDL",
        "summary": "Live countdowns to computer vision, ML, AI and NLP conference deadlines. Each countdown follows a "
                   "paper from submission through rebuttal to the decision, with search, filters, a planner and "
                   "calendar feeds.",
        "tags": ["Web app", "JavaScript"],
        "url": "https://conf-ddl.shyandram.dev/",
        "links": [("Live site", "https://conf-ddl.shyandram.dev/"), ("GitHub", "https://github.com/Shyandram/Conf-DDL")],
    },
    {
        "name": "Academic Paper Reviewer",
        "summary": "A multi-perspective peer-review skill for Codex and Claude, tuned for computer vision and ML papers: "
                   "five simulated reviewers, reproducible score aggregation and a prioritized revision roadmap.",
        "tags": ["Agent skill", "Python"],
        "url": "https://github.com/Shyandram/academic-paper-reviewer.skill",
        "links": [("GitHub", "https://github.com/Shyandram/academic-paper-reviewer.skill")],
    },
]

PUB_TYPES = {"journal": "Journal", "conference": "Conference", "preprint": "Preprint", "thesis": "Thesis"}

# ----------------------------------------------------------------------------
# Research pages. Topic overviews organize related work outside the project catalog.
# Each section can have figures with a path, alt text, and optional source.
# `fit` controls the card thumbnail: "contain" for diagrams, "cover" for photos.
# ----------------------------------------------------------------------------
OVERVIEW_PAGES = [
    {
        "slug": "diffusion-sr", "category": "restoration",
        "title": "Real-World Super-Resolution",
        "title_zh": "真實世界影像超解析度",
        "year": "2025-2026", "short": "Real-World SR",
        "summary": "Recovering detail from images with unknown degradations, from controllable restoration to mobile super-resolution.",
        "chips": ["Blind super-resolution", "Degradation modeling", "Diffusion"],
        "task_preview": (
            ("LQ", SR_DEMO_IMAGES[0], "Low-resolution view of a bicycle against a brick wall"),
            ("HQ", SR_DEMO_IMAGES[1], "High-resolution view of the same bicycle and brick wall"),
        ),
        "thumb_note": "Generated demo",
        "links": [("OD-CLIP preprint", "https://arxiv.org/abs/2512.10340"),
                  ("IDaS-SR preprint", "https://arxiv.org/abs/2604.24136"),
                  ("NTIRE 2026 report", "https://arxiv.org/abs/2604.17306")],
        "facts": [("Setting", "ACM Lab, NYCU, with MediaTek collaborators")],
        "sections": [
            {"id": "overview", "title": "Research focus", "html": """
<p>OD-CLIP represents unknown degradations, and IDaS-SR controls the balance between fidelity and generated detail.</p>
<p id="mobile-sr-benchmark">Our ACM_HCC team also evaluated 4× real-world super-resolution on mobile devices with IDaS-ESR. The <a href="https://arxiv.org/abs/2604.17306" target="_blank" rel="noopener">NTIRE 2026 report</a> compares perceptual quality and inference speed on the MediaTek Dimensity 8400.</p>"""},
            {"id": "ordinal-degradation", "title": "OD-CLIP", "html": """
<p>Textual priors help OD-CLIP learn a continuous representation of degradation severity. The <a href="https://arxiv.org/abs/2512.10340" target="_blank" rel="noopener">preprint</a> evaluates this representation in blind super-resolution.</p>"""},
            {"id": "one-step", "title": "One-step restoration", "sr_comparison": True,
             "evaluation": IDAS_STEERING_EVALUATION, "html": f"""
<p>IDaS-SR uses one diffusion step and a steering parameter to balance input fidelity with generated detail. <a href="idas-sr.html">Method and evaluation</a>.</p>
<p><a href="{IDAS_COMPARISON_FIGURE_URL}" target="_blank" rel="noopener">Open the paper’s real-world image comparison (Figure 3) ↗</a></p>"""},
        ],
    },
    {
        "slug": "dynamic-illuminance", "featured": True, "category": "enhancement",
        "title": "Dynamic Exposure Enhancement",
        "title_zh": "動態曝光影像增強",
        "year": "2024", "short": "Exposure Enhancement",
        "summary": "Correcting underexposure and overexposure across changing lighting conditions.",
        "chips": ["Exposure correction", "Gamma correction"],
        "thumb": EXPOSURE_RANGE_TASK_PREVIEW[0][1], "task_preview": EXPOSURE_RANGE_TASK_PREVIEW,
        "links": [("CPGA-DIA code", "https://github.com/Shyandram/CPGA-DIA.git")],
        "facts": [("Support", "NSTC Research Project and University Student Grant")],
        "sections": [
            {"id": "overview", "title": "Exposure range", "figures": [
                ("images/Dynamic Illuminance Enhancement/Illumination_Spectrum.webp",
                 "Illumination spectrum from dark to bright scenes")], "html": """
<p>Night scenes and bright daylight can both obscure image detail. This work studies one model for both exposure extremes and a scene-guided approach for adapting to different conditions.</p>"""},
            {"id": "cpga-dia", "title": "CPGA-DIA", "figures": [
                ("images/Dynamic Illuminance Enhancement/CPGADIA.webp", "CPGA-DIA architecture diagram")], "html": """
<p>CPGA-DIA uses channel priors and explicit gamma correction in a shared model for low-light enhancement and overexposure correction.</p>"""},
            {"id": "sgie", "title": "Scene-guided enhancement", "figures": [
                ("images/Dynamic Illuminance Enhancement/SGIE-CPGA.webp",
                 "Scene-guided image enhancement architecture")], "html": """
<p>SGIE uses scene cues and transfer learning to adapt a gamma-based enhancement model to different lighting conditions.</p>"""},
        ],
    },
    {
        "slug": "lightweight-enhancement", "category": "enhancement",
        "title": "Lightweight Image Enhancement",
        "title_zh": "輕量化影像增強",
        "year": "2024-2025", "short": "Lightweight Enhancement",
        "summary": "Using image priors to reduce the computation needed for low-light enhancement.",
        "chips": ["Low-light enhancement", "Image priors", "Edge deployment"],
        "thumb": "images/Lightweight Image Enhancement/exposure.webp", "task_preview": LOW_LIGHT_TASK_PREVIEW,
        "links": [("GitHub: CPGA-Net", "https://github.com/Shyandram/CPGA-Net-Pytorch.git"),
                  ("GitHub: CPGA-Net+", "https://github.com/Shyandram/CPGA-Net_Plus")],
        "facts": [("Deployment examples", "Core ML, TensorRT, OpenVINO")],
        "sections": [
            {"id": "overview", "title": "Research focus", "figures": [
                ("images/Lightweight Image Enhancement/exposure.webp", "Examples of different image exposures")], "html": """
<p>Channel priors and adaptive gamma correction let compact models account for illumination structure. This project studies how to use those priors at different compute budgets.</p>"""},
            {"id": "cpga-net", "title": "Compact enhancement", "html": """
<p>CPGA-Net combines bright and dark channel priors with learned gamma correction in a compact network. <a href="cpga-net.html">Method and evaluation</a>.</p>"""},
            {"id": "cpga-net-plus", "title": "Scalable enhancement", "html": """
<p>CPGA-Net+ adds attention for local and global illumination and evaluates a simplified inference variant. <a href="cpga-net-plus.html">Method and evaluation</a>.</p>"""},
            {"id": "driving", "title": "Exposure correction for driving", "html": """
<p>This study applies an atmospheric scattering model to exposure correction in driving scenes and evaluates the effect on object detection under difficult lighting.</p>"""},
            {"id": "edge-ai", "title": "Edge deployment", "html": """
<ul>
<li><a href="https://github.com/Shyandram/CPGA-Net-IOS" target="_blank" rel="noopener">iOS implementation</a> (Core ML)</li>
<li><a href="https://github.com/Shyandram/EdgeAI_LLIE-Jetson-Nano.git" target="_blank" rel="noopener">Jetson Nano</a> (TensorRT)</li>
<li><a href="https://github.com/Shyandram/EdgeAI_LLIE_NCS2.git" target="_blank" rel="noopener">Neural Compute Stick 2</a> (OpenVINO)</li>
</ul>"""},
        ],
    },
    {
        "slug": "weather-generation", "featured": False, "category": "generation",
        "title": "Weather Image Generation",
        "title_zh": "多樣天氣影像生成",
        "year": "2024", "short": "Weather Generation",
        "summary": "Generating fog, rain, and snow from clear images for training object detectors.",
        "chips": ["Data augmentation", "Weak supervision"],
        "thumb": "images/Weather Image Generation/concept.webp", "fit": "cover",
        "thumb_note": "AI-generated conceptual illustration",
        "links": [("Thesis (Chinese)", "https://hdl.handle.net/11296/xjgq5j"),
                  ("Preprint (English)", "https://dx.doi.org/10.2139/ssrn.4591716")],
        "facts": [("Model", "DGNDW"), ("Application", "Adverse-weather object detection")],
        "sections": [
            {"id": "overview", "title": "Weather synthesis", "figures": [
                ("images/Weather Image Generation/master_thiesis_illust.webp", "Weather transfer example")], "html": """
<p>DGNDW creates adverse-weather variants of clear images to supplement scarce training data for driving scenes.</p>"""},
            {"id": "techniques", "title": "Learning to preserve scene content", "figures": [
                ("images/Weather Image Generation/master_thiesis.webp", "DGNDW architecture")], "html": """
<p>The weakly supervised network uses triplet content loss to preserve scene structure while changing the weather. The study evaluates the generated images as augmentation for downstream object detection.</p>"""},
        ],
    },
    {
        "slug": "dehazing-sr", "featured": False, "category": "restoration",
        "title": "Image Dehazing",
        "title_zh": "影像除霧",
        "year": "2023", "short": "Image Dehazing",
        "summary": "Removing haze using joint super-resolution training or stereo and LiDAR depth cues.",
        "chips": ["Super-resolution", "Depth estimation"],
        "thumb": "images/DHSR/concept.webp", "fit": "cover",
        "thumb_note": "AI-generated conceptual illustration",
        "links": [("Joint training paper", "https://ieeexplore.ieee.org/document/10219494"),
                  ("Depth-assisted dehazing paper", "https://ieeexplore.ieee.org/document/10179550")],
        "facts": [("Context", "Undergraduate Research Excellence")],
        "sections": [
            {"id": "overview", "title": "Research focus", "html": """
<p>The project studies two questions in dehazing: how to reduce restoration compute, and how depth can help estimate haze transmission.</p>"""},
            {"id": "efficient", "title": "Joint dehazing and super-resolution", "figures": [
                ("images/DHSR/DHSR.webp", "Joint dehazing and super-resolution pipeline")], "html": """
<p>The first study trains the two tasks jointly to reduce the computation needed for restoration.</p>"""},
            {"id": "depth", "title": "Depth-assisted dehazing", "html": """
<p>The second study combines stereo depth estimation with LiDAR-assisted images to estimate transmission through haze.</p>"""},
        ],
    },
    {
        "slug": "hairstyle-recommendation", "featured": False, "category": "generation",
        "title": "Hairstyle Recommendation",
        "title_zh": "髮型推薦與試戴",
        "year": "2023", "short": "Hairstyle Recommendation", "award": "1st Place Award",
        "summary": "Recommending hairstyles by face shape and previewing cuts and colors on a portrait.",
        "chips": ["Face-shape analysis", "Image editing"],
        "links": [("Conference paper (PDF)",
                   "https://drive.google.com/file/d/1m5GMriR5bY0f0rRyLAGze6_Gpg2QH2Yc/view?usp=sharing")],
        "facts": [("Recognition", "CYCU EL Undergraduate Project Competition, 1st place")],
        "sections": [
            {"id": "overview", "title": "Virtual try-on", "html": """
<p>The interface brings hairstyle suggestions and visual previews into one workflow.</p>"""},
            {"id": "techniques", "title": "Recommendation and preview", "figures": [
                ("images/Hairstyle Recommendation System/hair_recommendation.webp", "Hairstyle recommendation and color preview pipeline")], "html": """
<p>Face-shape classification matches the portrait to candidate styles. Face swapping previews the chosen hairstyle, and color transfer simulates hair dye.</p>"""},
        ],
    },
    {
        "slug": "drone-survey", "featured": False, "category": "restoration",
        "title": "Aerial Image Super-Resolution",
        "title_zh": "無人機影像超解析度",
        "year": "2022-2023", "short": "Aerial Image SR",
        "summary": "A survey of super-resolution for small-object detection in drone imagery.",
        "chips": ["Drone imaging", "Survey"],
        "thumb": "images/aerial-concept.webp", "fit": "cover",
        "thumb_note": "AI-generated conceptual illustration",
        "links": [],
        "facts": [("Role", "Undergraduate project lead")],
        "sections": [
            {"id": "overview", "title": "Survey scope", "html": """
<p>The survey asks whether increasing image resolution can make small objects easier to detect in aerial views.</p>"""},
            {"id": "focus", "title": "Deployment constraints", "html": """
<p>The survey considers onboard compute, transmission bandwidth, and the feasibility of processing images in real time on edge hardware.</p>"""},
            {"id": "context", "title": "Research context", "html": """
<p>Part of the NSTC project <span lang="zh-TW">「基於深度學習的多任務超解析成像技術－以衛星、空拍及路側影像應用為例」</span>.</p>"""},
        ],
    },
    {
        "slug": "mask-detection", "featured": False, "category": "detection",
        "title": "Mask Detection &amp; Crowd Counting",
        "title_zh": "口罩配戴辨識與人流計數",
        "year": "2022-2025", "short": "Mask Detection and Counting", "award": "Creativity Award",
        "summary": "Classifying mask use and counting people in video using object detection and tracking.",
        "chips": ["Object detection", "Multi-object tracking"],
        "links": [("Journal paper (PDF)",
                   "https://drive.google.com/file/d/1aH6K4oJzWHm3O7tRLdsa136o_wgOWKWs/view?usp=sharing")],
        "facts": [("Recognition", "CYCU College Student Research Creativity Award")],
        "sections": [
            {"id": "overview", "title": "Counting under occlusion", "html": """
<p>People can be partially obscured in crowded scenes. This project combines mask classification with tracking to estimate people flow from video.</p>"""},
            {"id": "techniques", "title": "Detection and tracking", "figures": [
                ("images/Mask Detection & People Flow Systems/mask_wearing_cls.webp", "Mask classification and counting pipeline")],
             "html": """
<p>YOLOv5s classifies mask use as correct, incorrect, or absent. Deep SORT tracks detections across frames for counting.</p>"""},
        ],
    },
]

CATEGORIES = [
    ("all", "All"),
    ("enhancement", "Enhancement"),
    ("restoration", "Restoration & SR"),
    ("detection", "Detection"),
    ("generation", "Generation"),
]

# Method detail pages.
CPGA_METHOD_PAGE = {
    "slug": "cpga-net", "is_detail": True, "category": "enhancement", "title": "Compact Low-Light Enhancement",
    "parent_project": "lightweight-enhancement",
    "publication_ids": ("ijprai-2025",),
    "short": "Compact Enhancement", "title_zh": "輕量化低光影像增強", "year": "2025",
    "summary": "Low-light enhancement with a compact, prior-driven network.",
    "chips": ["Low-light enhancement", "Lightweight models"],
    "facts": [("Parameters", "25,000 (reported)"), ("Evaluation", "LOLv1 and LOLv2")],
    "thumb": LOW_LIGHT_TASK_PREVIEW[1][1],
    "links": [("Paper", "https://www.worldscientific.com/doi/full/10.1142/S0218001425540138"),
              ("Code", "https://github.com/Shyandram/CPGA-Net-Pytorch")],
    "bibtex": """@article{weng2025cpganet,
  title = {A Lightweight Low-Light Image Enhancement Network via Channel Prior and Gamma Correction},
  author = {Weng, Shyang-En and Miaou, Shaou-Gang and Christanto, Ricky},
  journal = {International Journal of Pattern Recognition and Artificial Intelligence},
  volume = {39},
  number = {12},
  year = {2025},
  doi = {10.1142/S0218001425540138}
}""",
    "sections": [
        {"id": "question", "title": "Research question", "html": """
<p>How much learned computation does low-light enhancement need when we build image priors into the model?</p>"""},
        {"id": "approach", "title": "Method", "figures": [CPGA_FIGURE], "html": """
<p>The network combines bright and dark channel priors with learned gamma correction. The follow-up <a href="cpga-net-plus.html">CPGA-Net+</a> uses these priors in attention for local and global processing.</p>"""},
        {"id": "evidence", "title": "Evaluation", "html": """
<p>The <a href="https://arxiv.org/html/2402.18147" target="_blank" rel="noopener">preprint</a> evaluates LOLv1 and LOLv2 and lists an NVIDIA GeForce RTX 3090. Its abstract and efficiency table report different inference times.</p>"""},
    ],
    "evaluation": CPGA_EVALUATION,
}
CPGA_PLUS_METHOD_PAGE = {
    "slug": "cpga-net-plus", "is_detail": True, "category": "enhancement", "title": "Scalable Low-Light Enhancement",
    "parent_project": "lightweight-enhancement",
    "publication_ids": ("cpganet-plus-2024",),
    "short": "Scalable Enhancement", "title_zh": "可調整運算量的低光影像增強", "year": "2024",
    "summary": "Illumination attention for low-light enhancement at different compute budgets.",
    "chips": ["Low-light enhancement", "Illumination priors"],
    "facts": [("Evaluation", "LOLv1 and LOLv2"), ("Variants", "Standard and simplified inference")],
    "thumb": LOW_LIGHT_TASK_PREVIEW[1][1],
    "links": [("Read the preprint", "https://arxiv.org/abs/2409.05274"),
              ("Code", "https://github.com/Shyandram/CPGA-Net_Plus")],
    "bibtex": """@article{weng2024rethinking,
  title = {Rethinking Theoretical Illumination for Efficient Low-Light Image Enhancement},
  author = {Weng, Shyang-En and Hsiao, Cheng-Yen and Lu, Li-Wei and Huang, Yu-Shen and Chen, Tzu-Han and Miaou, Shaou-Gang and Christanto, Ricky},
  journal = {arXiv preprint arXiv:2409.05274},
  year = {2024},
  doi = {10.48550/arXiv.2409.05274}
}""",
    "sections": [
        {"id": "question", "title": "Research question", "html": """
<p>Can we simplify local processing at inference while keeping enhancement quality?</p>"""},
        {"id": "approach", "title": "Method", "figures": [CPGA_PLUS_FIGURE], "html": """
<p>CPGA-Net+ extends <a href="cpga-net.html">CPGA-Net</a> with attention for local detail and global illumination. Its Block Design Simplification variant removes local blocks at inference.</p>"""},
        {"id": "evidence", "title": "Evaluation", "html": """
<p>The preprint evaluates paired LOLv1 and LOLv2 images and uses NIQE for unpaired images. The experiments used an NVIDIA GeForce RTX 3090.</p>"""},
    ],
    "evaluation": {
        "source": "https://arxiv.org/html/2409.05274v4#S4",
        "caption": "CPGA-Net+ and its simplified variant on LOLv1, as reported in Table I.",
        "columns": ("Model", "PSNR (dB)", "Parameters (M)", "FLOPs (G)"),
        "rows": (
            ("CPGA-Net+", "22.53", "0.060", "9.356"),
            ("CPGA-Net+ (BDSF)", "22.53", "0.020", "2.141"),
        ),
        "note": "In the reported LOLv1 comparison, the simplified variant uses fewer operations at the same PSNR.",
    },
}
IDAS_METHOD_PAGE = {
    "slug": "idas-sr", "is_detail": True, "category": "restoration", "title": "Controllable One-Step Super-Resolution",
    "parent_project": "diffusion-sr",
    "publication_ids": ("osdiff-2026",),
    "short": "One-Step Restoration", "title_zh": "可控單步影像超解析度", "year": "2026",
    "summary": "One-step super-resolution with control over how much detail the model generates.",
    "chips": ["Super-resolution", "One-step diffusion"],
    "facts": [("Task", "Real-world super-resolution"), ("Sampling", "One diffusion step")],
    "links": [("Read the preprint", "https://arxiv.org/abs/2604.24136")],
    "bibtex": """@article{weng2026idassr,
  title = {Bridging Restoration and Generation in One-step Diffusion for Real-World Image Super-Resolution},
  author = {Weng, Shyang-En and Liao, Yi-Cheng and Xu, Yu-Syuan and Yuan, Chia-Hung and Chiu, Wei-Chen and Huang, Ching-Chun},
  journal = {arXiv preprint arXiv:2604.24136},
  year = {2026},
  doi = {10.48550/arXiv.2604.24136}
}""",
    "sections": [
        {"id": "question", "title": "Research question", "html": """
<p>Can a single diffusion step preserve control over fidelity and perceptual realism?</p>"""},
        {"id": "approach", "title": "Method", "html": """
<p>Manifold inversion aligns the low-quality latent with the pretrained diffusion trajectory. A steering parameter adjusts the amount of stochasticity during sampling.</p>"""},
        {"id": "evidence", "title": "Evaluation and limitations", "html": """
<p>Evaluation uses paired RealSR and DRealSR and unpaired RealPhoto60. The main comparison sets steering to 0.6. Auxiliary modules add inference cost relative to simpler one-step models.</p>
<p><a href="https://arxiv.org/html/2604.24136v3#S4" target="_blank" rel="noopener">Evaluation settings and examples ↗</a> · <a href="https://arxiv.org/html/2604.24136v3#S1" target="_blank" rel="noopener">Steering comparison in Figure 1 ↗</a></p>"""},
    ],
}

PROJECTS = (CPGA_METHOD_PAGE, CPGA_PLUS_METHOD_PAGE, IDAS_METHOD_PAGE, *OVERVIEW_PAGES)
