from django.shortcuts import render


def home(request):
    context = {
        "wunderkind_tags": [
            "Django 6",
            "PostgreSQL 16",
            "Terraform (Azure)",
            "Cloudflare R2",
            "Docker",
            "Caddy",
            "GitHub Actions",
            "Claude AI",
            "Gemini",
        ],
        "hrbot_tags": [
            "Python 3.12",
            "FastAPI",
            "aiogram 3",
            "aiosqlite (WAL)",
            "Telegram Mini App",
            "HMAC-SHA256",
            "openpyxl",
            "Docker",
        ],
        "exambot_tags": [
            "Python 3.13",
            "pyTelegramBotAPI",
            "SQLite",
            "ReportLab PDF",
            "Docker",
            "Railway",
        ],
        "examcook_tags": [
            "Web Portal",
            "Advisory Board",
            "Maintenance",
            "Study Archive",
        ],
        "skills": {
            "Cloud & Infra": [
                "Azure (VM, VNet, NSG)",
                "AWS (EC2, S3, IAM)",
                "Cloudflare R2",
                "Docker",
                "Kubernetes (Kubespray, RBAC)",
                "Caddy",
                "Nginx",
                "Railway",
            ],
            "IaC & CI/CD": [
                "Terraform",
                "GitHub Actions (GHCR)",
                "GitLab CI/CD",
                "Jenkins",
            ],
            "Backend & Data": [
                "Python",
                "Django",
                "Django REST Framework",
                "FastAPI",
                "aiogram 3",
                "PostgreSQL",
                "SQLite (WAL)",
                "HMAC / JWT",
                "Bash",
                "Linux",
            ],
            "AI & Tooling": [
                "Claude API",
                "Gemini API",
                "Telegram Mini Apps & Bots",
                "PDF Extraction",
                "ReportLab",
                "pytest",
            ],
        },
    }
    return render(request, "core/home.html", context)
