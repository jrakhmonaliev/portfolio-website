PORTFOLIO_DATA = {
    "en": {
        "projects": [
            {
                "name": "Wunderkind Online Exam Platform",
                "short": "WK",
                "logo": "/static/logos/wunderkind.png",
                "logo_bg": "#141416",
                "logo_pad": "p-2",
                "status": "Live",
                "is_live": True,
                "description": (
                    "PDF-to-web online exam platform used by a local learning center. Turns static IELTS & CEFR "
                    "paper tests into live, timed browser exams for 100+ students at once — with a teacher Control Room, "
                    "cloud audio streaming, instant AI Writing feedback (Claude & Gemini), and 266 passing tests."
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
                "name": "Telegram Automation — Hiring App & Test Checker",
                "short": "TG",
                "logo": "/static/logos/telegram-suite.svg",
                "logo_bg": "transparent",
                "logo_pad": "p-0",
                "status": "5 Branches",
                "is_live": False,
                "description": (
                    "Built for Intellect_uz & Sirius Education across 5 school branches to remove manual hiring "
                    "spreadsheets and paper test marking. Candidates apply inside Telegram with a photo and 60s voice "
                    "intro (auto-exported to Excel per branch), while the test checker grades answers and builds ranked PDF reports."
                ),
                "primary_url": "https://github.com/jrakhmonaliev/hrbot",
                "primary_label": "HR Bot",
                "secondary_url": "https://github.com/jrakhmonaliev/exambot",
                "secondary_label": "Exam Bot",
                "tags": [
                    "FastAPI",
                    "aiogram 3",
                    "Telegram Mini App",
                    "Excel Export",
                    "PDF Reports",
                    "Docker",
                ],
            },
            {
                "name": "Tayyib.io — Halal Ingredient Checker",
                "short": "TY",
                "logo": "/static/logos/tayyib.png",
                "logo_bg": "#ffffff",
                "logo_pad": "p-0.5",
                "status": "Open Source",
                "is_live": False,
                "description": (
                    "Halal ingredient checker app and REST API that saves shoppers from manually googling E-codes "
                    "and food additives. Classifies 156+ additives by madhab (Hanafi, Maliki, Shafi'i, Hanbali), "
                    "looks up product barcodes via Open Food Facts, and reads ingredient labels straight from photos."
                ),
                "primary_url": "https://github.com/jrakhmonaliev/tayyibio",
                "primary_label": "github.com/jrakhmonaliev/tayyibio",
                "secondary_url": None,
                "secondary_label": None,
                "tags": [
                    "Django 6",
                    "DRF",
                    "JWT",
                    "Open Food Facts",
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
                "role": "Backend & DevOps Engineer (Contract & Teaching)",
                "location": "Tashkent / Fergana",
                "dates": "Apr 2026 — Present",
                "bullets": [
                    "Built and run wunderkindlc.uz, a PDF-to-web online exam platform converting traditional IELTS & CEFR paper tests into live timed browser exams for 100+ students at once (Django, PostgreSQL, AI Writing feedback, 266 tests).",
                    "Automated Linux servers, domains, DNS, firewalls, and HTTPS (Caddy) across AWS and recently Azure using Terraform, Docker, and GitHub Actions — turning deploys into a single Git push.",
                    "Eliminated manual job applications and paper test grading across 5 school branches with a bilingual Telegram hiring app (Excel export) and an automated PDF test-checker bot.",
                    "Led zero-to-production bootcamps at IT Center for 40 beginners — 15 Foundation students (programming basics) and 25 Python Backend students (Django, APIs, Git, deployment) — via weekly code reviews.",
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
                    "Partnered with senior engineers from Hungary to deploy and troubleshoot Linux Kubernetes clusters for banking test environments.",
                    "Maintained GitLab CI pipelines across dev, UAT, and production, fixing failed builds to keep releases on track.",
                    "Moved manual server setup into Terraform configs and set up Kubernetes RBAC access controls for 10+ engineers.",
                ],
            },
        ],
        "skills": {
            "Cloud & DevOps": [
                "AWS", "Azure", "Terraform", "Docker", "Kubernetes", "Kubespray",
                "GitHub Actions", "GitLab CI", "Caddy", "Cloudflare R2",
            ],
            "Backend & Data": [
                "Python", "SQL", "Linux", "Bash", "Django", "DRF", "FastAPI",
                "aiogram 3", "PostgreSQL", "SQLite", "REST APIs",
            ],
            "Networking & Security": [
                "DNS & Domains", "HTTP/HTTPS & TLS", "Firewalls",
                "Kubernetes RBAC", "JWT",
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
                "name": "Wunderkind Online Exam Platform",
                "short": "WK",
                "logo": "/static/logos/wunderkind.png",
                "logo_bg": "#141416",
                "logo_pad": "p-2",
                "status": "Live",
                "is_live": True,
                "description": (
                    "Онлайн-платформа формата PDF-to-web для mock-экзаменов IELTS и CEFR. Превращает обычные "
                    "бумажные/PDF-тесты в живые экзамены в браузере с таймером для 100+ студентов одновременно — "
                    "с Control Room для преподавателя, аудио из облака, мгновенным AI-разбором Writing (Claude и Gemini) и 266 автотестами."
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
                "name": "Telegram-автоматизация — Найм и Проверка тестов",
                "short": "TG",
                "logo": "/static/logos/telegram-suite.svg",
                "logo_bg": "transparent",
                "logo_pad": "p-0",
                "status": "5 филиалов",
                "is_live": False,
                "description": (
                    "Сделал для Intellect_uz и Sirius Education на 5 филиалов, чтобы убрать ручной сбор анкет в таблицах "
                    "и ручную проверку тестов. Кандидаты подаются прямо в Telegram (фото и 60-сек голосовое, автовыгрузка в Excel по филиалам), "
                    "а бот проверки тестов автоматически считает баллы и собирает PDF-рейтинг."
                ),
                "primary_url": "https://github.com/jrakhmonaliev/hrbot",
                "primary_label": "HR Bot",
                "secondary_url": "https://github.com/jrakhmonaliev/exambot",
                "secondary_label": "Exam Bot",
                "tags": [
                    "FastAPI",
                    "aiogram 3",
                    "Telegram Mini App",
                    "Excel Export",
                    "PDF Reports",
                    "Docker",
                ],
            },
            {
                "name": "Tayyib.io — Проверка халяль-ингредиентов",
                "short": "TY",
                "logo": "/static/logos/tayyib.png",
                "logo_bg": "#ffffff",
                "logo_pad": "p-0.5",
                "status": "Open Source",
                "is_live": False,
                "description": (
                    "Приложение и REST API для проверки халяльности продуктов, чтобы не гуглить вручную E-коды "
                    "на упаковке. Проверяет 156+ добавок по 4 мазхабам (ханафитский, маликитский, шафиитский, ханбалитский), "
                    "ищет товары по штрихкоду через Open Food Facts и считывает состав прямо с фото этикетки."
                ),
                "primary_url": "https://github.com/jrakhmonaliev/tayyibio",
                "primary_label": "github.com/jrakhmonaliev/tayyibio",
                "secondary_url": None,
                "secondary_label": None,
                "tags": [
                    "Django 6",
                    "DRF",
                    "JWT",
                    "Open Food Facts",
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
                "role": "Backend & DevOps Engineer (Контракты и преподавание)",
                "location": "Ташкент / Фергана",
                "dates": "Апр 2026 — сейчас",
                "bullets": [
                    "Сделал и поддерживаю wunderkindlc.uz — PDF-to-web платформу, переводящую бумажные тесты IELTS/CEFR в живые онлайн-экзамены для 100+ студентов одновременно (Django, PostgreSQL, AI-проверка Writing, 266 тестов).",
                    "Автоматизировал Linux-серверы, домены, DNS, файрволы и HTTPS (Caddy) в AWS и недавно в Azure через Terraform, Docker и GitHub Actions — деплой в один git push.",
                    "Убрал ручной сбор анкет и ручную проверку тестов в 5 филиалах школ: сделал Telegram HR-сервис (автовыгрузка в Excel) и бота для проверки тестов с PDF-рейтингами.",
                    "Обучил 40 студентов с нуля в буткемпах IT Center: 15 студентов Foundation (основы программирования) и 25 студентов Python Backend (Django, REST API, Git и деплой) через еженедельные code review.",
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
                    "Поднимал и отлаживал Linux Kubernetes-кластеры для тестовых сред банка вместе с senior-инженерами из Венгрии.",
                    "Поддерживал CI/CD-пайплайны в GitLab CI для dev, UAT и production, разбирая падения сборок.",
                    "Перенёс ручную настройку серверов в Terraform и настроил разграничение прав Kubernetes RBAC для команды из 10+ инженеров.",
                ],
            },
        ],
        "skills": {
            "Cloud & DevOps": [
                "AWS", "Azure", "Terraform", "Docker", "Kubernetes", "Kubespray",
                "GitHub Actions", "GitLab CI", "Caddy", "Cloudflare R2",
            ],
            "Backend & Data": [
                "Python", "SQL", "Linux", "Bash", "Django", "DRF", "FastAPI",
                "aiogram 3", "PostgreSQL", "SQLite", "REST APIs",
            ],
            "Networking & Security": [
                "DNS & Domains", "HTTP/HTTPS & TLS", "Firewalls",
                "Kubernetes RBAC", "JWT",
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
                "name": "Wunderkind Online Exam Platform",
                "short": "WK",
                "logo": "/static/logos/wunderkind.png",
                "logo_bg": "#141416",
                "logo_pad": "p-2",
                "status": "Live",
                "is_live": True,
                "description": (
                    "Oddiy qog‘oz va PDF IELTS/CEFR testlarini jonli online brauzer imtihoniga aylantiruvchi "
                    "PDF-to-web platforma. Bir vaqtda 100+ o‘quvchi taymer bilan imtihon topshiradi, o‘qituvchi "
                    "Control Room’dan kuzatadi, AI (Claude va Gemini) Writing’ni tez tekshiradi (266 ta autotest)."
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
                "name": "Telegram Automation — HR App va Test Checker",
                "short": "TG",
                "logo": "/static/logos/telegram-suite.svg",
                "logo_bg": "transparent",
                "logo_pad": "p-0",
                "status": "5 filial",
                "is_live": False,
                "description": (
                    "Intellect_uz va Sirius Education’ning 5 ta filiali uchun qo‘lda ariza yig‘ish va qog‘oz test "
                    "tekshirishni to‘liq avtomatlashtirgan Telegram tizimi. Nomzodlar Telegram’da rasm va 60s ovozli "
                    "tanishtiruv yuboradi (HR uchun Excel’ga tayyor chiqadi), test checker bot esa javoblarni tekshirib PDF reyting chiqaradi."
                ),
                "primary_url": "https://github.com/jrakhmonaliev/hrbot",
                "primary_label": "HR Bot",
                "secondary_url": "https://github.com/jrakhmonaliev/exambot",
                "secondary_label": "Exam Bot",
                "tags": [
                    "FastAPI",
                    "aiogram 3",
                    "Telegram Mini App",
                    "Excel Export",
                    "PDF Reports",
                    "Docker",
                ],
            },
            {
                "name": "Tayyib.io — Halol tarkib tekshiruvchi ilova",
                "short": "TY",
                "logo": "/static/logos/tayyib.png",
                "logo_bg": "#ffffff",
                "logo_pad": "p-0.5",
                "status": "Open Source",
                "is_live": False,
                "description": (
                    "Mahsulot qadog‘idagi E-kod va qo‘shimchalarni qo‘lda Google’dan qidirish muammosini yechadigan "
                    "halol tarkib tekshiruvchi app va REST API. 156+ qo‘shimchani 4 mazhab bo‘yicha ajratadi, "
                    "shtrix-kodni Open Food Facts’dan tekshiradi va rasm orqali tarkibni o‘qiydi."
                ),
                "primary_url": "https://github.com/jrakhmonaliev/tayyibio",
                "primary_label": "github.com/jrakhmonaliev/tayyibio",
                "secondary_url": None,
                "secondary_label": None,
                "tags": [
                    "Django 6",
                    "DRF",
                    "JWT",
                    "Open Food Facts",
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
                "role": "Backend & DevOps Engineer (Contract & Teaching)",
                "location": "Toshkent / Farg‘ona",
                "dates": "Apr 2026 — hozir",
                "bullets": [
                    "wunderkindlc.uz — qog‘oz/PDF IELTS va CEFR testlarini bir vaqtda 100+ o‘quvchi topshiradigan jonli online brauzer imtihoniga aylantiruvchi PDF-to-web platformani yaratdim va yuritaman (Django, PostgreSQL, AI Writing, 266 test).",
                    "AWS va yaqinda Azure’da Linux serverlar, domen, DNS, firewall va HTTPS (Caddy) ni Terraform, Docker hamda GitHub Actions orqali bitta git push’da deploy bo‘ladigan qilib avtomatlashtirdim.",
                    "5 ta maktab filialida qo‘lda ariza yig‘ish va qog‘oz test tekshirishni avtomatlashtirdim: Telegram HR ilovasi (Excel export) va avtomatik PDF reyting chiqaruvchi test checker bot qildim.",
                    "IT Center bootcamp’larida jami 40 nafar boshlovchini noldan o‘qitdim: 15 nafar Foundation (dasturlash asoslari) va 25 nafar Python Backend (Django, API, Git va deploy) o‘quvchilari.",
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
                    "Vengriyalik senior muhandislar bilan birga bankning test muhitlari uchun Linux Kubernetes cluster’larini o‘rnatdik va sozladik.",
                    "Dev, UAT va production uchun GitLab CI pipeline’larini yuritib, xatolarni tez bartaraf qildim.",
                    "Qo‘lda qilinadigan server sozlamalarini Terraform’ga o‘tkazdim va 10+ muhandis uchun Kubernetes RBAC huquqlarini sozladim.",
                ],
            },
        ],
        "skills": {
            "Cloud & DevOps": [
                "AWS", "Azure", "Terraform", "Docker", "Kubernetes", "Kubespray",
                "GitHub Actions", "GitLab CI", "Caddy", "Cloudflare R2",
            ],
            "Backend & Data": [
                "Python", "SQL", "Linux", "Bash", "Django", "DRF", "FastAPI",
                "aiogram 3", "PostgreSQL", "SQLite", "REST APIs",
            ],
            "Networking & Security": [
                "DNS & Domains", "HTTP/HTTPS & TLS", "Firewalls",
                "Kubernetes RBAC", "JWT",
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
