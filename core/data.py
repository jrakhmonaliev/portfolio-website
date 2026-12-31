PROJECTS = [
    {
        "name": "Wunderkind Exam Platform",
        "short": "WK",
        "badge_bg": "#1d4ed8",
        "badge_fg": "#ffffff",
        "status": "Live",
        "description": (
            "Production IELTS Academic & CEFR Multi-Level testing platform (266 passing tests) serving "
            "30+ concurrent classroom candidates with synchronized Control Room launches, Claude & Gemini "
            "PDF exam ingestion, AI Writing evaluation with Band-7 rewrites, and Cloudflare R2 audio streaming."
        ),
        "primary_url": "https://wunderkindlc.uz",
        "primary_label": "wunderkindlc.uz",
        "secondary_url": "https://github.com/jrakhmonaliev/wunderkind-ielts-platform",
        "secondary_label": "GitHub",
        "tags": [
            "Django 6",
            "PostgreSQL 16",
            "Terraform (Azure)",
            "Cloudflare R2",
            "Docker",
            "Caddy",
            "Claude & Gemini",
        ],
    },
    {
        "name": "Telegram Suite — HR Mini App & Exam Bot",
        "short": "TG",
        "badge_bg": "#7c3aed",
        "badge_fg": "#ffffff",
        "status": "5 Branches",
        "description": (
            "Contract Telegram platform built for Intellect_uz & Sirius Education across 5 school and "
            "learning-center branches. Pairs a bilingual (UZ/RU) FastAPI + aiogram 3 hiring Mini App "
            "(photo & 60s voice capture, HMAC-SHA256 auth, branch-scoped HR dashboard, .xlsx export) "
            "with an automated exam-grading bot generating Uzbek/Cyrillic ReportLab PDF leaderboards."
        ),
        "primary_url": "https://github.com/jrakhmonaliev/hrbot",
        "primary_label": "HR Bot",
        "secondary_url": "https://github.com/jrakhmonaliev/exambot",
        "secondary_label": "Exam Bot",
        "tags": [
            "FastAPI",
            "aiogram 3",
            "Telegram Mini App",
            "SQLite WAL",
            "HMAC-SHA256",
            "ReportLab PDF",
            "Docker",
        ],
    },
    {
        "name": "Tayyib.io",
        "short": "TY",
        "badge_bg": "#059669",
        "badge_fg": "#ffffff",
        "status": "Open Source",
        "description": (
            "Halal ingredient analyzer and REST API with per-madhab rulings (Hanafi, Maliki, Shafi'i, Hanbali). "
            "Parses 156+ indexed additives & E-codes, looks up barcodes via Open Food Facts, extracts labels "
            "with Groq Vision OCR, and exposes JWT-authenticated OpenAPI/Swagger endpoints."
        ),
        "primary_url": "https://github.com/jrakhmonaliev/tayyibio",
        "primary_label": "github.com/jrakhmonaliev/tayyibio",
        "secondary_url": None,
        "secondary_label": None,
        "tags": [
            "Django 6",
            "DRF",
            "SimpleJWT",
            "Groq Vision",
            "Open Food Facts",
            "Swagger",
            "Docker",
        ],
    },
    {
        "name": "ExamCook — WIUT Portal",
        "short": "EC",
        "badge_bg": "#27272a",
        "badge_fg": "#fafafa",
        "status": "Live",
        "description": (
            "University-wide academic portal serving WIUT students. Serving as Advisory Board Member & "
            "Maintainer — curating past exam papers, structured study guides, and academic revision materials."
        ),
        "primary_url": "https://examcook.wiut.uz",
        "primary_label": "examcook.wiut.uz",
        "secondary_url": None,
        "secondary_label": None,
        "tags": [
            "Web Portal",
            "Advisory Board",
            "Maintenance",
            "Study Archive",
        ],
    },
]

EXPERIENCE = [
    {
        "company": "Wunderkind LC, Intellect_uz & IT Center",
        "short": "WK",
        "role": "Backend & DevOps Engineer (Contract & Instruction)",
        "location": "Tashkent / Fergana",
        "dates": "Apr 2026 — Present",
        "bullets": [
            "Architected and operate wunderkindlc.uz (Django 6, PostgreSQL 16, 266 tests) — a live IELTS & CEFR exam platform serving 30+ concurrent classroom candidates with AI PDF extraction and Writing grading.",
            "Automated cloud delivery via Terraform on Azure (VM, VNet, NSG, Static IP), Docker behind Caddy, Cloudflare R2 audio streaming, and GitHub Actions publishing to GHCR.",
            "Built a contract Telegram operations suite for Intellect_uz & Sirius Education across 5 branches — combining a bilingual FastAPI + aiogram 3 HR Mini App (HMAC-SHA256 auth, voice/photo capture, .xlsx exports) with an automated exam-grading PDF bot — and mentored 25+ Python backend students at IT Center.",
        ],
    },
    {
        "company": "Ipoteka-Bank (OTP Group)",
        "short": "IB",
        "role": "DevOps Engineer",
        "location": "Tashkent",
        "dates": "Jun — Oct 2024",
        "bullets": [
            "Provisioned highly available Kubernetes clusters on RHEL via Kubespray for regulated UAT banking workloads alongside senior engineers from Hungary.",
            "Built and maintained multi-stage GitLab CI and Jenkins pipelines across dev, UAT, and production environments.",
            "Replaced manual environment setup with declarative Terraform IaC modules and enforced namespace-scoped Kubernetes RBAC policies across 10+ engineers.",
        ],
    },
]

SKILLS = {
    "Cloud & DevOps": [
        "Azure",
        "AWS",
        "Terraform",
        "Docker",
        "Kubernetes",
        "Kubespray",
        "GitHub Actions",
        "GitLab CI",
        "Caddy",
        "Cloudflare R2",
    ],
    "Backend & Data": [
        "Python",
        "Django",
        "DRF",
        "FastAPI",
        "aiogram 3",
        "PostgreSQL",
        "SQLite",
        "REST APIs",
        "JWT / HMAC",
        "Linux",
        "Bash",
    ],
    "AI & Tooling": [
        "Claude API",
        "Gemini API",
        "Groq Vision",
        "Telegram Mini Apps",
        "ReportLab PDF",
        "pytest",
    ],
}

EDUCATION = [
    {
        "school": "Westminster International University in Tashkent",
        "short": "WI",
        "degree": "BSc (Hons) Computer Science",
        "dates": "2026 — 2030",
    },
    {
        "school": "PDP University",
        "short": "PD",
        "degree": "Pearson BTEC Level 3 Foundation Diploma in IT — Distinction",
        "dates": "2023 — 2024",
    },
]

CERTIFICATIONS = [
    {
        "name": "IBM Applied DevOps Engineering Professional Certificate",
        "issuer": "IBM · Coursera",
        "date": "Dec 2023",
        "url": "https://www.coursera.org/account/accomplishments/specialization/BD6AHL9EAWTN",
    },
    {
        "name": "DevOps on AWS Specialization",
        "issuer": "Amazon Web Services · Coursera",
        "date": "Mar 2024",
        "url": None,
    },
    {
        "name": "Meta Backend Developer Professional Certificate",
        "issuer": "Meta · Coursera",
        "date": "Nov 2023",
        "url": "https://www.coursera.org/account/accomplishments/specialization/H3APLLKU537B",
    },
    {
        "name": "IELTS 7.5",
        "issuer": "Full Professional Proficiency · English",
        "date": "C1",
        "url": None,
    },
]
