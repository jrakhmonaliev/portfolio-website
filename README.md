# Portfolio

Personal portfolio and Markdown blog built with Django, Tailwind CSS, Docker, Caddy, Terraform (Azure), and GitHub Actions.

**Live:** [https://java-rakhmonaliev.uz](https://java-rakhmonaliev.uz)

## Features

- Portfolio overview covering projects, experience, skills, education, certifications, and contact links
- Trilingual interface (**EN / RU / UZ**) with cookie persistence and `?lang=` deep-link support
- Built-in Markdown blog powered by Django Admin and `mistune`
- Fail-closed admin protection designed for public repositories:
  - In production (`DEBUG=False`), the admin route is **not mounted at all** unless `ADMIN_URL` is set in server `.env` to a non-default secret path
  - Optional `ADMIN_ENABLED` toggle and `ADMIN_ALLOWED_IPS` allowlist (unauthorized IPs get `404`)
  - Built-in per-IP brute-force lockout (5 failed login attempts → 15-minute `429` cooldown)
- Lightweight production deployment targeting Azure's `Standard_B1s` VM (1 vCPU / 1 GB RAM + 2 GB swap) with SQLite on a Docker volume, WhiteNoise static files, and automatic HTTPS via Caddy

## Project Structure

```text
portfolio/          Django settings and URL routing
core/               Portfolio views, admin protection middleware, tests
blog/               Markdown blog models, views, admin
templates/          HTML templates
static/             Static assets (resume.pdf)
docker/             Container entrypoint (migrations + Gunicorn)
deploy/
  docker-compose.yml
  Caddyfile
  .env.example
  terraform/        Azure VM, VNet, NSG, Static IP, cloud-init
.github/workflows/  CI tests, GHCR Docker build, SSH deploy
```

## Local Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
python manage.py migrate
python manage.py runserver
```

Run tests:

```bash
python manage.py test
```

## Deploying to Azure (Student Plan)

### 1. Provision the Azure VM with Terraform

Default SKU is `Standard_B1s` (1 vCPU, 1 GB RAM) in `denmarkeast` with a 2 GB swapfile and Docker pre-installed via `cloud-init.yaml`.

```bash
az login
cd deploy/terraform
cp terraform.tfvars.example terraform.tfvars   # set subscription_id
terraform init
terraform apply
```

Note the `public_ip` output.

### 2. Configure the Server (`/opt/portfolio`)

Generate a secret key and an unguessable admin URL locally:

```bash
python3 -c "import secrets; print('SECRET_KEY=' + secrets.token_urlsafe(48)); print('ADMIN_URL=' + secrets.token_urlsafe(24) + '/')"
```

Copy `deploy/docker-compose.yml`, `deploy/Caddyfile`, and a filled `.env` (based on `deploy/.env.example`) into `/opt/portfolio/` on the VM, then start the stack:

```bash
scp deploy/docker-compose.yml deploy/Caddyfile azureuser@<PUBLIC_IP>:/opt/portfolio/
ssh azureuser@<PUBLIC_IP>
cd /opt/portfolio
nano .env
docker compose up -d
docker compose exec web python manage.py createsuperuser
```

Once DNS points to `<PUBLIC_IP>`, update `SITE_ADDRESS=your-domain.com`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, and `SECURE_COOKIES=True` in `/opt/portfolio/.env` and run `docker compose up -d` for automatic Let's Encrypt HTTPS.

### 3. GitHub Actions CI/CD

Push to `main` runs Django checks and tests, builds and pushes the image to GHCR (`ghcr.io/<owner>/<repo>:latest`), and deploys to the VM over SSH.

Configure these repository secrets in GitHub:

| Secret | Value |
| --- | --- |
| `VM_HOST` | `public_ip` from Terraform output |
| `VM_SSH_KEY` | Private SSH key matching `ssh_public_key_path` |
