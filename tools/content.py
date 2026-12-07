"""Single source of truth for the site's content.

Edit this file, then run `python3 tools/build.py` to regenerate the HTML.
Strings marked "html" may contain inline markup (<strong>, <em>, <a>).
"""

SITE_URL = "https://shyandram.dev/"
NAME = "Shyang-En Weng"
PROFESSIONAL_TITLE = "Computer Vision Engineer and Researcher"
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
WEATHER_THESIS_URL = "https://www.airitilibrary.com/Article/Detail/U0017-1812202411462301"

# ----------------------------------------------------------------------------
# Home page
# ----------------------------------------------------------------------------
ABOUT = (
    "I’m a PhD candidate in Computer Science and Engineering at National Yang Ming Chiao Tung University (NYCU) "
    "and hold dual master’s degrees from the University of Wisconsin–Milwaukee and Chung Yuan Christian University. "
    "My research focuses on image processing, pattern recognition, and deep learning, with projects in image restoration, "
    "object detection and tracking, and image generation. I care about the gap between a promising model "
    "and a system that holds up in the real world."
)
HOME_ABOUT_BRIEF = (
    "My work spans image processing, pattern recognition, and deep learning, with projects in restoration, "
    "detection, and generation."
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

# Each research direction is connected to an example from a public project.
RESEARCH_DIRECTIONS = (
    ("Restore",
     "Recover detail, color, and visibility from degraded imagery. My work includes low-light and exposure enhancement, "
     "dehazing, and real-world super-resolution.",
     "Image enhancement", "projects/lightweight-enhancement.html"),
    ("Recognize",
     "Turn visual signals into reliable, useful information. I use object detection and tracking to classify mask use "
     "and count people in video, including scenes where people partly block one another.",
     "Detection and tracking", "projects/mask-detection.html"),
    ("Generate",
     "Change the appearance of an image while preserving the content that matters. I study how to generate fog, rain, "
     "and snow in clear scenes to augment training data for object detection.",
     "Weather image generation", "projects/weather-generation.html"),
    ("Deploy",
     "Keep models efficient enough for practical environments. My public implementations run lightweight vision models "
     "through Core ML, TensorRT, and OpenVINO on mobile and edge devices.",
     "Edge deployment examples", "projects/lightweight-enhancement.html#edge-ai"),
)

# Curated public research methods and their project sections.
FEATURED_RESEARCH = (
    ("lightweight-enhancement", "Using image priors to brighten low-light images with less computation.",
     (("Compact model", "cpga-net"), ("Scalable model", "cpga-net-plus"))),
    ("diffusion-sr", "Recovering fine detail from images with unknown degradations.",
     (("OD-CLIP", "ordinal-degradation"), ("One-step method", "one-step"))),
    ("dynamic-illuminance", "Correcting underexposure and overexposure across changing lighting conditions.",
     (("Exposure correction", "cpga-dia"), ("Scene guidance", "sgie"))),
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
OD_CLIP_PREPRINT_URL = "https://arxiv.org/abs/2512.10340v2"
NTIRE_MOBILE_SR_REPORT_URL = "https://arxiv.org/abs/2604.17306v1"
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
        "links": [("arXiv:2604.17306v1", NTIRE_MOBILE_SR_REPORT_URL)],
    },
    {
        "project": "diffusion-sr", "project_section": "ordinal-degradation",
        "id": "zephir-2025", "year": 2025, "type": "preprint", "selected": False,
        "title": "Learning Ordinal Degradation Representations with Textual Priors for Diffusion-Based "
                 "Blind Image Super-Resolution",
        "authors": "Yi-Cheng Liao, Shyang-En Weng, Yu-Syuan Xu, Chia-Hung Yuan, Wei-Chen Chiu, Ching-Chun Huang",
        "venue": "arXiv preprint", "date": "11 Dec 2025", "arxiv_revised": "2026-08-06",
        "links": [("arXiv:2512.10340v2", OD_CLIP_PREPRINT_URL)],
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
        "id": "jit-2025", "year": 2025, "type": "journal", "selected": True,
        "project": "mask-detection", "project_section": "techniques",
        "title": "An Integrated Approach to Mask Wearing Classification and Crowd Counting in Public Spaces "
                 "Using YOLOv5s and Deep SORT",
        "authors": "Shyang-En Weng, Ying-Cheng Lin, Ming-Yao Liang, Shaou-Gang Miaou",
        "venue": "Journal of Internet Technology, vol. 26, no. 4, pp. 423-434", "date": "Jul 2025",
        "links": [("JIT article", "https://jit.ndhu.edu.tw/article/view/3181"),
                  ("PDF", "https://drive.google.com/file/d/1aH6K4oJzWHm3O7tRLdsa136o_wgOWKWs/view?usp=sharing")],
    },
    {
        "id": "cpganet-plus-2024", "year": 2024, "type": "preprint", "selected": False,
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
        "id": "thesis-2024", "year": 2024, "type": "thesis", "selected": True,
        "project": "weather-generation", "project_section": "overview",
        "title": "用於生成不同天氣影像的端到端深度學習生成網路", "lang": "zh-TW",
        "authors": "Shyang-En Weng",
        "venue": "Master's Thesis, CYCU", "date": "2024",
        "links": [("Thesis on Airiti Library", WEATHER_THESIS_URL)],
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
        "links": [("OD-CLIP preprint", OD_CLIP_PREPRINT_URL),
                  ("IDaS-SR preprint", "https://arxiv.org/abs/2604.24136"),
                  ("NTIRE 2026 report", NTIRE_MOBILE_SR_REPORT_URL)],
        "facts": [("Setting", "ACM Lab, NYCU, with MediaTek collaborators")],
        "sections": [
            {"id": "overview", "title": "Research focus", "html": f"""
<p>Low-resolution images can lose detail through multiple unknown degradations. This project studies two parts of the problem: how to represent what happened to the input and how to control the detail generated during restoration.</p>
<h3 id="mobile-sr-benchmark">Mobile super-resolution at NTIRE 2026</h3>
<p>The challenge asked teams to upscale real-world images by a factor of four while keeping inference practical on a mobile device. Our ACM_HCC team participated in the benchmark on the MediaTek Dimensity 8400. The <a href="{NTIRE_MOBILE_SR_REPORT_URL}" target="_blank" rel="noopener">challenge report ↗</a> explains how the track weighed image quality and speed.</p>"""},
            {"id": "ordinal-degradation", "title": "OD-CLIP", "html": f"""
<p>Blind super-resolution starts with a low-resolution image whose degradation is unknown. Mild and heavy blur remove different amounts of detail, so estimating severity can help guide restoration. Real inputs can also combine several degradations.</p>
<h3>Modeling degradation type and severity</h3>
<p>Ordinal Degradation CLIP (OD-CLIP) uses textual priors to learn a continuous representation from low-quality images. It captures the degradation type and its relative severity. The continuous scale lets it interpolate between severity levels seen during training. A diffusion model uses this information to guide restoration.</p>
<h3>What the evaluation found</h3>
<p>The authors report that OD-CLIP ranked degradation levels and modeled perceptual distances more accurately than the tested baselines. On real-world super-resolution benchmarks, conditioning on OD-CLIP helped preserve scene structure and fidelity for inputs with unknown or mixed degradations.</p>
<p><a href="{OD_CLIP_PREPRINT_URL}" target="_blank" rel="noopener">Read the OD-CLIP preprint ↗</a></p>"""},
            {"id": "one-step", "title": "IDaS-SR · One-step restoration", "sr_comparison": True,
             "evaluation": IDAS_STEERING_EVALUATION, "html": f"""
<p>One-step diffusion speeds up super-resolution, but a fixed restoration mapping limits how much new detail the model can generate. IDaS-SR anchors the degraded input to the pretrained diffusion trajectory and uses a single steering parameter to control generation in one inference step.</p>
<p>The DRealSR comparison below shows the trade-off between no steering and the default setting. See the <a href="idas-sr.html">method and evaluation</a> for how the control works, or open the <a href="{IDAS_COMPARISON_FIGURE_URL}" target="_blank" rel="noopener">paper’s real-world image comparison (Figure 3) ↗</a>.</p>"""},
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
<p>A road scene can lose detail in deep shadows at night or bright highlights in daylight. This project studies two ways to handle those conditions: a shared model for both exposure extremes and a scene-guided method that adapts to different lighting.</p>"""},
            {"id": "cpga-dia", "title": "CPGA-DIA", "figures": [
                ("images/Dynamic Illuminance Enhancement/CPGADIA.webp", "CPGA-DIA architecture diagram")], "html": """
<p>CPGA-DIA uses feature selection and gamma correction to handle underexposure and overexposure in one end-to-end model. Gamma controls the brightness response, and the method estimates lighting-related factors that can be adjusted explicitly.</p>
<p>The <a href="https://doi.org/10.1007/s11760-024-03519-0" target="_blank" rel="noopener">journal study ↗</a> evaluates the shared model across varied lighting conditions in driving scenes.</p>"""},
            {"id": "sgie", "title": "Scene-guided enhancement", "figures": [
                ("images/Dynamic Illuminance Enhancement/SGIE-CPGA.webp",
                 "Scene-guided image enhancement architecture")], "html": """
<p>SGIE studies how to reuse a gamma-based enhancement model across different illumination environments. It uses scene cues and transfer learning to make the adjustment depend on the scene. The study focuses on adaptation across lighting environments, while CPGA-DIA focuses on handling both exposure extremes in one model.</p>"""},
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
<p>Low-light images need brightness correction without losing detail. This project tests how much computation can be saved by building image priors into the model, then studies when additional local and global processing is worth the cost.</p>"""},
            {"id": "cpga-net", "title": "Compact enhancement", "html": """
<p>CPGA-Net combines bright and dark channel priors with learned gamma correction. The paper compares its 25,000-parameter model with an 18,000-parameter distilled version. The <a href="cpga-net.html#evidence">evaluation</a> shows how the smaller variant reduces cost and how that affects image quality on LOLv1.</p>"""},
            {"id": "cpga-net-plus", "title": "Scalable enhancement", "html": """
<p>CPGA-Net+ extends the same priors with attention for local detail and global illumination. Its simplified inference variant removes local blocks. In the <a href="cpga-net-plus.html#evidence">reported LOLv1 comparison</a>, that version used fewer operations and achieved the same PSNR as the full CPGA-Net+ model.</p>"""},
            {"id": "driving", "title": "Exposure correction for driving", "html": """
<p>This study uses an atmospheric scattering model to correct exposure in driving scenes. The downstream test is object detection under difficult lighting, where brightening the image is useful only if the detector can make use of the recovered cues.</p>"""},
            {"id": "edge-ai", "title": "Edge deployment", "html": """
<p>The public implementations cover mobile and embedded inference on three platforms.</p>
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
        "links": [("Thesis on Airiti Library", WEATHER_THESIS_URL),
                  ("Preprint (English)", "https://dx.doi.org/10.2139/ssrn.4591716")],
        "facts": [("Model", "DGNDW"), ("Application", "Adverse-weather object detection")],
        "sections": [
            {"id": "overview", "title": "Weather synthesis", "figures": [
                ("images/Weather Image Generation/master_thiesis_illust.webp", "Weather transfer example")], "html": """
<p>Collecting driving images across fog, rain and snow can leave gaps in object detection training data. DGNDW generates variants of a clear driving scene so the same scene can appear under several weather conditions.</p>"""},
            {"id": "techniques", "title": "Learning to preserve scene content", "figures": [
                ("images/Weather Image Generation/master_thiesis.webp", "DGNDW architecture")], "html": """
<p>The weakly supervised method uses a triplet content loss to retain scene structure while changing the weather. Keeping the layout matters because the generated images are intended for object detection training.</p>
<p>The thesis evaluates the generated images as training augmentation for a downstream object detector.</p>"""},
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
<p>The two studies tackle different parts of dehazing. One uses joint training with super-resolution to reduce restoration cost. The other estimates how much haze attenuates the scene using depth and LiDAR cues.</p>"""},
            {"id": "efficient", "title": "Joint dehazing and super-resolution", "figures": [
                ("images/DHSR/DHSR.webp", "Joint dehazing and super-resolution pipeline")], "html": """
<p>The joint-training study pairs dehazing with super-resolution to reduce the computational requirements of restoration. The <a href="https://ieeexplore.ieee.org/document/10219494" target="_blank" rel="noopener">IS3C paper ↗</a> describes the pipeline and its evaluation.</p>"""},
            {"id": "depth", "title": "Depth-assisted dehazing", "html": """
<p>The second study estimates scene depth with a stereo network and uses the LiDAR point cloud to estimate the scattering coefficient. These estimates feed an atmospheric scattering model to recover the dehazed image.</p>
<p>The <a href="https://ieeexplore.ieee.org/document/10179550" target="_blank" rel="noopener">ICASI paper ↗</a> reports improved object detection relative to the dehazing methods it tested.</p>"""},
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
<p>The system helps a user choose a candidate hairstyle and see how the cut and color might look on their own portrait.</p>"""},
            {"id": "techniques", "title": "Recommendation and preview", "figures": [
                ("images/Hairstyle Recommendation System/hair_recommendation.webp", "Hairstyle recommendation and color preview pipeline")], "html": """
<p>Face-shape classification narrows the list of styles. After the user picks a candidate, face swapping previews the cut on the portrait and color transfer previews the effect of dye.</p>"""},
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
<p>Small objects can occupy only a few pixels in a drone image. This survey examines whether super-resolution can make those objects easier to detect.</p>"""},
            {"id": "focus", "title": "Deployment constraints", "html": """
<p>The survey considers where super-resolution could run. Onboard processing is constrained by compute and real-time latency, while sending imagery elsewhere is constrained by bandwidth.</p>"""},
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
<p>The system answers two questions from the same video: how people are wearing masks and how many people are moving through the scene. Crowds make the second task harder when people partially obscure one another.</p>"""},
            {"id": "techniques", "title": "Detection and tracking", "figures": [
                ("images/Mask Detection & People Flow Systems/mask_wearing_cls.webp", "Mask classification and counting pipeline")],
             "html": """
<p>YOLOv5s classifies mask use as correct, incorrect, or absent. Deep SORT links detections across adjacent frames so repeated sightings can be associated with the same person for counting. The <a href="https://jit.ndhu.edu.tw/article/view/3181" target="_blank" rel="noopener">journal article ↗</a> describes the combined system.</p>"""},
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
<p>Bright and dark channel priors provide cues about illumination. A small network combines those cues with learned gamma correction to adjust brightness. The study also distills interpretable factors into a smaller model to test how much computation it can save.</p>
<p>The follow-up <a href="cpga-net-plus.html">Scalable Low-Light Enhancement</a> uses these priors in attention for local and global processing.</p>"""},
        {"id": "evidence", "title": "Evaluation", "html": """
<p>On LOLv1, the distilled variant uses fewer parameters and operations, with lower PSNR than the full model. The <a href="https://arxiv.org/html/2402.18147v2#S4" target="_blank" rel="noopener">preprint ↗</a> also evaluates LOLv2 and lists an NVIDIA GeForce RTX 3090. Its abstract and efficiency table report different inference times.</p>"""},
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
<p>CPGA-Net+ adds separate processing for local detail and global illumination to the <a href="cpga-net.html">compact model</a>. Block Design Simplification tests whether the local blocks can act as an auxiliary branch and be dropped at inference to reduce computation.</p>"""},
        {"id": "evidence", "title": "Evaluation", "html": """
<p>The table compares the full and simplified variants on the same paired LOLv1 benchmark. The preprint also evaluates paired LOLv2 images and uses the no-reference metric NIQE on unpaired images. The experiments used an NVIDIA GeForce RTX 3090.</p>"""},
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
<p>Multi-step diffusion can generate convincing details, but repeated sampling is costly. This study asks whether a single diffusion step can keep enough control to adjust the balance between preserving the input and generating plausible detail.</p>"""},
        {"id": "approach", "title": "Method", "html": """
<p><strong>Manifold anchoring.</strong> The method estimates where the low-quality latent belongs on the pretrained diffusion trajectory and uses inversion to align it to that point.</p>
<p><strong>Degradation-aware sampling.</strong> From that anchor, a single steering parameter adjusts the sampling position and interpolates the noise together. This controls how much stochastic detail the model generates in one step.</p>"""},
        {"id": "evidence", "title": "Evaluation and limitations", "html": """
<p>The paper evaluates paired images from RealSR and DRealSR and unpaired images from RealPhoto60. In the <a href="diffusion-sr.html#one-step">DRealSR steering comparison</a>, the default setting of 0.6 raises the no-reference quality score CLIPIQA but also increases LPIPS, indicating a larger perceptual distance from the reference.</p>
<p>The method still has an efficiency cost: auxiliary modules add inference overhead relative to simpler one-step models.</p>
<p><a href="https://arxiv.org/html/2604.24136v3#S4" target="_blank" rel="noopener">Evaluation settings and examples ↗</a> · <a href="https://arxiv.org/html/2604.24136v3#S1" target="_blank" rel="noopener">Steering comparison in Figure 1 ↗</a></p>"""},
    ],
}

PROJECTS = (CPGA_METHOD_PAGE, CPGA_PLUS_METHOD_PAGE, IDAS_METHOD_PAGE, *OVERVIEW_PAGES)
