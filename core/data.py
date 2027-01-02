PORTFOLIO_DATA = {
    "en": {
        "projects": [
            {
                "name": "Wunderkind Exam Platform",
                "short": "WK",
                "logo": "/static/logos/wunderkind.png",
                "logo_bg": "#141416",
                "logo_pad": "p-2",
                "status": "Live",
                "is_live": True,
                "description": (
                    "IELTS Academic & CEFR mock exam platform (266 passing tests) used by a local learning center. "
                    "Handles 30+ students taking a mock together from a teacher Control Room, extracts PDF exam "
                    "papers via Claude & Gemini, grades Writing with Band-7 rewrites, and streams audio from Cloudflare R2."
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
                "logo": "/static/logos/telegram-suite.svg",
                "logo_bg": "transparent",
                "logo_pad": "p-0",
                "status": "5 Branches",
                "is_live": False,
                "description": (
                    "Built for Intellect_uz & Sirius Education across 5 school and learning-center branches. "
                    "Includes a bilingual (UZ/RU) FastAPI + aiogram 3 hiring Mini App (photo & 60s voice intro, "
                    "HMAC-SHA256 Telegram auth, per-branch HR dashboard, .xlsx export) and an exam-checking bot "
                    "that generates A4 PDF rankings with ReportLab."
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
                "logo": "/static/logos/tayyib.png",
                "logo_bg": "#ffffff",
                "logo_pad": "p-0.5",
                "status": "Open Source",
                "is_live": False,
                "description": (
                    "Halal ingredient checker and REST API with per-madhab rulings (Hanafi, Maliki, Shafi'i, Hanbali). "
                    "Checks 156+ indexed additives & E-codes, looks up barcodes via Open Food Facts, reads label "
                    "photos using Groq Vision OCR, and includes JWT auth and Swagger API docs."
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
                "logo": "/static/logos/examcook.svg",
                "logo_bg": "transparent",
                "logo_pad": "p-0",
                "status": "Live",
                "is_live": True,
                "description": (
                    "Study portal used by WIUT students. I help maintain the site and keep past exam papers, "
                    "notes, and revision guides organized for each semester."
                ),
                "primary_url": "https://examcook.wiut.uz",
                "primary_label": "examcook.wiut.uz",
                "secondary_url": None,
                "secondary_label": None,
                "tags": [
                    "Web Portal",
                    "Advisory Board",
                    "Maintainer",
                    "Study Archive",
                ],
            },
        ],
        "experience": [
            {
                "company": "Wunderkind LC, Intellect_uz & IT Center",
                "short": "WK",
                "logo": "/static/logos/wunderkind.png",
                "logo_bg": "#141416",
                "logo_pad": "p-2",
                "role": "Backend & DevOps Developer (Contract & Teaching)",
                "location": "Tashkent / Fergana",
                "dates": "Apr 2026 — Present",
                "bullets": [
                    "Built and run wunderkindlc.uz (Django 6, PostgreSQL 16, 266 tests) — a live IELTS & CEFR mock platform handling 30+ students at once, with AI PDF exam parsing and Writing feedback.",
                    "Set up the full Azure deploy pipeline with Terraform (VM, VNet, NSG, Static IP), Docker behind Caddy, Cloudflare R2 audio streaming, and GitHub Actions pushing to GHCR.",
                    "Built a Telegram hiring Mini App (FastAPI + aiogram 3, voice/photo capture, .xlsx export) and PDF exam-ranking bot for Intellect_uz & Sirius Education (5 branches), and taught Python backend to 25+ students at IT Center.",
                ],
            },
            {
                "company": "Ipoteka-Bank (OTP Group)",
                "short": "IB",
                "logo": "/static/logos/ipotekabank.png",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "role": "DevOps Engineer",
                "location": "Tashkent",
                "dates": "Jun — Oct 2024",
                "bullets": [
                    "Set up HA Kubernetes clusters on RHEL with Kubespray for internal UAT environments alongside senior engineers from Hungary.",
                    "Maintained GitLab CI and Jenkins pipelines across dev, UAT, and production.",
                    "Moved manual server setup into Terraform configs and managed Kubernetes RBAC policies for 10+ engineers.",
                ],
            },
        ],
        "skills": {
            "Cloud & DevOps": [
                "Azure", "AWS", "Terraform", "Docker", "Kubernetes", "Kubespray",
                "GitHub Actions", "GitLab CI", "Caddy", "Cloudflare R2",
            ],
            "Backend & Data": [
                "Python", "Django", "DRF", "FastAPI", "aiogram 3", "PostgreSQL",
                "SQLite", "REST APIs", "JWT / HMAC", "Linux", "Bash",
            ],
            "AI & Tools": [
                "Claude API", "Gemini API", "Groq Vision", "Telegram Mini Apps",
                "ReportLab PDF", "pytest",
            ],
        },
        "education": [
            {
                "school": "Westminster International University in Tashkent",
                "short": "WI",
                "logo": "/static/logos/wiut.png",
                "logo_bg": "#003e7e",
                "logo_pad": "p-0",
                "degree": "BSc (Hons) Computer Science",
                "dates": "2026 — 2030",
            },
            {
                "school": "PDP University",
                "short": "PD",
                "logo": "/static/logos/pdp.png",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "degree": "Pearson BTEC Level 3 Foundation Diploma in IT — Distinction",
                "dates": "2023 — 2024",
            },
        ],
        "certifications": [
            {
                "name": "IBM Applied DevOps Engineering Professional Certificate",
                "logo": "/static/logos/ibm.svg",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "issuer": "IBM · Coursera",
                "date": "Dec 2023",
                "url": "https://www.coursera.org/account/accomplishments/specialization/BD6AHL9EAWTN",
            },
            {
                "name": "DevOps on AWS Specialization",
                "logo": "/static/logos/aws.svg",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "issuer": "Amazon Web Services · Coursera",
                "date": "Mar 2024",
                "url": None,
            },
            {
                "name": "Meta Backend Developer Professional Certificate",
                "logo": "/static/logos/meta.svg",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "issuer": "Meta · Coursera",
                "date": "Nov 2023",
                "url": "https://www.coursera.org/account/accomplishments/specialization/H3APLLKU537B",
            },
            {
                "name": "IELTS 7.5",
                "logo": "/static/logos/ielts.svg",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "issuer": "English · C1",
                "date": "C1",
                "url": None,
            },
        ],
    },
    "ru": {
        "projects": [
            {
                "name": "Wunderkind Exam Platform",
                "short": "WK",
                "logo": "/static/logos/wunderkind.png",
                "logo_bg": "#141416",
                "logo_pad": "p-2",
                "status": "Live",
                "is_live": True,
                "description": (
                    "Платформа для mock-экзаменов IELTS Academic и CEFR (266 тестов), которой каждый день "
                    "пользуется учебный центр. Держит 30+ студентов одновременно через Control Room, парсит "
                    "PDF-экзамены через Claude и Gemini, проверяет Writing с рерайтом на Band 7 и стримит аудио с Cloudflare R2."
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
                "logo": "/static/logos/telegram-suite.svg",
                "logo_bg": "transparent",
                "logo_pad": "p-0",
                "status": "5 филиалов",
                "is_live": False,
                "description": (
                    "Сделал для Intellect_uz и Sirius Education на 5 филиалов школ и учебных центров. "
                    "Внутри — HR Mini App (UZ/RU) на FastAPI + aiogram 3 (фото, 60-сек голосовое, Telegram "
                    "HMAC-SHA256 auth, панель по филиалам, экспорт в .xlsx) и Exam Bot, который проверяет ответы и собирает PDF-рейтинг через ReportLab."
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
                "logo": "/static/logos/tayyib.png",
                "logo_bg": "#ffffff",
                "logo_pad": "p-0.5",
                "status": "Open Source",
                "is_live": False,
                "description": (
                    "Сервис и REST API для проверки халяльности ингредиентов по 4 мазхабам (ханафитский, маликитский, "
                    "шафиитский, ханбалитский). База на 156+ добавок и E-кодов, поиск по штрихкоду через Open Food Facts, "
                    "OCR этикеток через Groq Vision, JWT auth и Swagger."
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
                "name": "ExamCook — портал WIUT",
                "short": "EC",
                "logo": "/static/logos/examcook.svg",
                "logo_bg": "transparent",
                "logo_pad": "p-0",
                "status": "Live",
                "is_live": True,
                "description": (
                    "Учебный портал для студентов WIUT. Помогаю поддерживать сайт и собирать прошлые экзамены, "
                    "конспекты и материалы для подготовки."
                ),
                "primary_url": "https://examcook.wiut.uz",
                "primary_label": "examcook.wiut.uz",
                "secondary_url": None,
                "secondary_label": None,
                "tags": [
                    "Web Portal",
                    "Advisory Board",
                    "Maintainer",
                    "Study Archive",
                ],
            },
        ],
        "experience": [
            {
                "company": "Wunderkind LC, Intellect_uz & IT Center",
                "short": "WK",
                "logo": "/static/logos/wunderkind.png",
                "logo_bg": "#141416",
                "logo_pad": "p-2",
                "role": "Backend & DevOps Developer (Контракты и преподавание)",
                "location": "Ташкент / Фергана",
                "dates": "Апр 2026 — сейчас",
                "bullets": [
                    "Сделал с нуля и поддерживаю wunderkindlc.uz (Django 6, PostgreSQL 16, 266 тестов) — платформу IELTS/CEFR на 30+ студентов одновременно, с AI-парсингом PDF и проверкой Writing.",
                    "Настроил deploy в Azure через Terraform (VM, VNet, NSG, Static IP), Docker за Caddy, аудио-стриминг через Cloudflare R2 и GitHub Actions с пушем в GHCR.",
                    "Сделал HR Mini App (FastAPI + aiogram 3, фото/голос, экспорт .xlsx) и Exam Bot с PDF-рейтингами для Intellect_uz и Sirius Education (5 филиалов), а также обучил 25+ студентов Python backend в IT Center.",
                ],
            },
            {
                "company": "Ipoteka-Bank (OTP Group)",
                "short": "IB",
                "logo": "/static/logos/ipotekabank.png",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "role": "DevOps Engineer",
                "location": "Ташкент",
                "dates": "Июн — Окт 2024",
                "bullets": [
                    "Поднимал HA-кластеры Kubernetes на RHEL через Kubespray для UAT-сред банка вместе с senior-инженерами из Венгрии.",
                    "Поддерживал CI/CD-пайплайны в GitLab CI и Jenkins для dev, UAT и production.",
                    "Перенёс ручную настройку серверов в Terraform и настраивал Kubernetes RBAC для команды из 10+ инженеров.",
                ],
            },
        ],
        "skills": {
            "Cloud & DevOps": [
                "Azure", "AWS", "Terraform", "Docker", "Kubernetes", "Kubespray",
                "GitHub Actions", "GitLab CI", "Caddy", "Cloudflare R2",
            ],
            "Backend & Data": [
                "Python", "Django", "DRF", "FastAPI", "aiogram 3", "PostgreSQL",
                "SQLite", "REST APIs", "JWT / HMAC", "Linux", "Bash",
            ],
            "AI & Tools": [
                "Claude API", "Gemini API", "Groq Vision", "Telegram Mini Apps",
                "ReportLab PDF", "pytest",
            ],
        },
        "education": [
            {
                "school": "Westminster International University in Tashkent (WIUT)",
                "short": "WI",
                "logo": "/static/logos/wiut.png",
                "logo_bg": "#003e7e",
                "logo_pad": "p-0",
                "degree": "BSc (Hons) Computer Science",
                "dates": "2026 — 2030",
            },
            {
                "school": "PDP University",
                "short": "PD",
                "logo": "/static/logos/pdp.png",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "degree": "Pearson BTEC Level 3 Foundation Diploma in IT — Distinction",
                "dates": "2023 — 2024",
            },
        ],
        "certifications": [
            {
                "name": "IBM Applied DevOps Engineering Professional Certificate",
                "logo": "/static/logos/ibm.svg",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "issuer": "IBM · Coursera",
                "date": "Дек 2023",
                "url": "https://www.coursera.org/account/accomplishments/specialization/BD6AHL9EAWTN",
            },
            {
                "name": "DevOps on AWS Specialization",
                "logo": "/static/logos/aws.svg",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "issuer": "Amazon Web Services · Coursera",
                "date": "Мар 2024",
                "url": None,
            },
            {
                "name": "Meta Backend Developer Professional Certificate",
                "logo": "/static/logos/meta.svg",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "issuer": "Meta · Coursera",
                "date": "Ноя 2023",
                "url": "https://www.coursera.org/account/accomplishments/specialization/H3APLLKU537B",
            },
            {
                "name": "IELTS 7.5",
                "logo": "/static/logos/ielts.svg",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "issuer": "Английский · C1",
                "date": "C1",
                "url": None,
            },
        ],
    },
    "uz": {
        "projects": [
            {
                "name": "Wunderkind Exam Platform",
                "short": "WK",
                "logo": "/static/logos/wunderkind.png",
                "logo_bg": "#141416",
                "logo_pad": "p-2",
                "status": "Live",
                "is_live": True,
                "description": (
                    "O‘quv markazi har kuni ishlatadigan IELTS Academic va CEFR mock platformasi (266 ta test). "
                    "Control Room orqali 30+ o‘quvchi bir vaqtda imtihon topshiradi, Claude va Gemini PDF testlarni "
                    "parse qiladi, Writing’ni Band-7 rewrite bilan tekshiradi, audio esa Cloudflare R2 dan stream bo‘ladi."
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
                "logo": "/static/logos/telegram-suite.svg",
                "logo_bg": "transparent",
                "logo_pad": "p-0",
                "status": "5 filial",
                "is_live": False,
                "description": (
                    "Intellect_uz va Sirius Education’ning 5 ta filiali uchun qilingan Telegram tizimi. "
                    "Ichida FastAPI + aiogram 3 da qilingan UZ/RU HR Mini App (rasm, 60s ovozli xabar, "
                    "HMAC-SHA256 Telegram auth, filial HR dashboard, .xlsx export) va ReportLab’da A4 PDF reyting chiqaradigan Exam Bot bor."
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
                "logo": "/static/logos/tayyib.png",
                "logo_bg": "#ffffff",
                "logo_pad": "p-0.5",
                "status": "Open Source",
                "is_live": False,
                "description": (
                    "4 mazhab (Hanafiy, Molikiy, Shofe’iy, Hanbaliy) bo‘yicha halol tarkib tekshiruvchi web app va REST API. "
                    "156+ E-kod va ingredient bazasi, Open Food Facts orqali barcode lookup, Groq Vision OCR bilan "
                    "rasmdan tarkib o‘qish, JWT auth va Swagger docs."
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
                "logo": "/static/logos/examcook.svg",
                "logo_bg": "transparent",
                "logo_pad": "p-0",
                "status": "Live",
                "is_live": True,
                "description": (
                    "WIUT talabalari ishlatadigan study portal. Saytni yuritishda va eski imtihonlar, "
                    "konspektlar hamda tayyorlov materiallarini tartibga solishda qatnashaman."
                ),
                "primary_url": "https://examcook.wiut.uz",
                "primary_label": "examcook.wiut.uz",
                "secondary_url": None,
                "secondary_label": None,
                "tags": [
                    "Web Portal",
                    "Advisory Board",
                    "Maintainer",
                    "Study Archive",
                ],
            },
        ],
        "experience": [
            {
                "company": "Wunderkind LC, Intellect_uz & IT Center",
                "short": "WK",
                "logo": "/static/logos/wunderkind.png",
                "logo_bg": "#141416",
                "logo_pad": "p-2",
                "role": "Backend & DevOps Developer (Contract & Teaching)",
                "location": "Toshkent / Farg‘ona",
                "dates": "Apr 2026 — hozir",
                "bullets": [
                    "wunderkindlc.uz (Django 6, PostgreSQL 16, 266 ta test) ni noldan qildim va yuritaman — bir vaqtda 30+ o‘quvchi kiradigan IELTS va CEFR mock platforma, AI PDF parsing va Writing tekshirish bilan.",
                    "Azure’da Terraform (VM, VNet, NSG, Static IP), Caddy ortida Docker, Cloudflare R2 audio streaming va GHCR’ga push qiladigan GitHub Actions CI/CD ni yo‘lga qo‘ydim.",
                    "Intellect_uz va Sirius Education’ning 5 ta filiali uchun Telegram HR Mini App (FastAPI + aiogram 3, rasm/ovoz, .xlsx export) va PDF reytingli Exam Bot qildim, hamda IT Center’da 25+ o‘quvchiga Python backend o‘rgatdim.",
                ],
            },
            {
                "company": "Ipoteka-Bank (OTP Group)",
                "short": "IB",
                "logo": "/static/logos/ipotekabank.png",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "role": "DevOps Engineer",
                "location": "Toshkent",
                "dates": "Iyun — Okt 2024",
                "bullets": [
                    "Vengriyalik senior muhandislar bilan birga bankning UAT muhitlari uchun RHEL’da Kubespray orqali HA Kubernetes cluster’lar ko‘tardik.",
                    "Dev, UAT va production uchun GitLab CI va Jenkins’da CI/CD pipeline’larni yuritdim.",
                    "Qo‘lda qilinadigan server sozlamalarini Terraform’ga o‘tkazdim va 10+ muhandis uchun Kubernetes RBAC policy’larni sozladim.",
                ],
            },
        ],
        "skills": {
            "Cloud & DevOps": [
                "Azure", "AWS", "Terraform", "Docker", "Kubernetes", "Kubespray",
                "GitHub Actions", "GitLab CI", "Caddy", "Cloudflare R2",
            ],
            "Backend & Data": [
                "Python", "Django", "DRF", "FastAPI", "aiogram 3", "PostgreSQL",
                "SQLite", "REST APIs", "JWT / HMAC", "Linux", "Bash",
            ],
            "AI & Tools": [
                "Claude API", "Gemini API", "Groq Vision", "Telegram Mini Apps",
                "ReportLab PDF", "pytest",
            ],
        },
        "education": [
            {
                "school": "Westminster International University in Tashkent (WIUT)",
                "short": "WI",
                "logo": "/static/logos/wiut.png",
                "logo_bg": "#003e7e",
                "logo_pad": "p-0",
                "degree": "BSc (Hons) Computer Science",
                "dates": "2026 — 2030",
            },
            {
                "school": "PDP University",
                "short": "PD",
                "logo": "/static/logos/pdp.png",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "degree": "Pearson BTEC Level 3 Foundation Diploma in IT — Distinction",
                "dates": "2023 — 2024",
            },
        ],
        "certifications": [
            {
                "name": "IBM Applied DevOps Engineering Professional Certificate",
                "logo": "/static/logos/ibm.svg",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "issuer": "IBM · Coursera",
                "date": "Dek 2023",
                "url": "https://www.coursera.org/account/accomplishments/specialization/BD6AHL9EAWTN",
            },
            {
                "name": "DevOps on AWS Specialization",
                "logo": "/static/logos/aws.svg",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "issuer": "Amazon Web Services · Coursera",
                "date": "Mar 2024",
                "url": None,
            },
            {
                "name": "Meta Backend Developer Professional Certificate",
                "logo": "/static/logos/meta.svg",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "issuer": "Meta · Coursera",
                "date": "Noy 2023",
                "url": "https://www.coursera.org/account/accomplishments/specialization/H3APLLKU537B",
            },
            {
                "name": "IELTS 7.5",
                "logo": "/static/logos/ielts.svg",
                "logo_bg": "#ffffff",
                "logo_pad": "p-1.5",
                "issuer": "Ingliz tili · C1",
                "date": "C1",
                "url": None,
            },
        ],
    },
}


def get_portfolio_data(lang="en"):
    return PORTFOLIO_DATA.get(lang, PORTFOLIO_DATA["en"])
