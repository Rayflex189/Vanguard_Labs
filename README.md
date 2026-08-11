# Vanguard Labs – Digital Engineering Agency Portfolio

A modern, production-ready portfolio website for **Vanguard Labs** built using **Django 5.x**, **Tailwind CSS**, **Vanilla JavaScript**, **Heroicons**, **WhiteNoise + Gunicorn**, and dark glassmorphic styling.

## Stack & Architecture

- **Backend**: Django 5.x, Python 3.12, SQLite (Local Dev) / PostgreSQL ready.
- **Frontend**: HTML5, Tailwind CSS, Vanilla JavaScript (No React, Vue, or Alpine).
- **Icons**: Font Awesome 6.5 & Heroicons SVG.
- **Animations**: CSS keyframe animations, Intersection Observer API, Canvas Particles system.
- **Deployment Ready**: WhiteNoise Brotli/Gzip static compression + Gunicorn WSGI.

---

## Directory Structure

```
Vanguard_Labs/
├── vanguard_labs/            # Django project settings, URLs, WSGI, ASGI
├── core/                     # SiteSettings, CompanyStats, FAQ, Newsletter, Home/About/Process views, custom tags
├── portfolio/                # Project, ProjectImage, Category, Technology models & views (Case Studies, JS search)
├── services/                 # Service model & interactive service views
├── team/                     # TeamMember model & crew views
├── contact/                  # ContactMessage model, validation form, views & email notification architecture
├── blog/                     # BlogPost, Tag, BlogCategory models & views with Markdown support
├── testimonials/             # Testimonial & Client models + Vanilla JS carousel
├── dashboard/                # Agency Admin Overview Dashboard
├── static/                   # CSS (Tailwind + glassmorphism) & Vanilla JS modules
│   ├── css/style.css
│   └── js/                   # main.js, particles.js, typing.js, search_filter.js, carousel.js, etc.
├── templates/                # Reusable HTML5 templates & partials
├── media/                    # Uploaded media assets
├── manage.py
├── requirements.txt
└── README.md
```

---

## Quick Start & Setup

1. **Activate Virtual Environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .\.venv\Scripts\activate
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Database Migrations**:
   ```bash
   python manage.py makemigrations core portfolio services team contact blog testimonials dashboard
   python manage.py migrate
   ```

4. **Seed Demo Data**:
   ```bash
   python manage.py seed_data
   ```
   *Creates superuser `admin` / `admin123` along with demo projects, case studies, team members, blog posts, services, stats, and testimonials.*

5. **Collect Static Files (WhiteNoise)**:
   ```bash
   python manage.py collectstatic --noinput
   ```

6. **Start Development Server**:
   ```bash
   python manage.py runserver 127.0.0.1:8000
   ```
   Open `http://127.0.0.1:8000/` in your browser.

---

## Key Features

- **Hero Typing Animation & Canvas Particles**: Interactive nodes on Hero section with typing tagline.
- **Instant JS Portfolio Search & Filtering**: Live category tabs and instant title/client search.
- **Deep Case Study Pages**: Comprehensive project storytelling (Problem Statement, Research, Solution, Process, Results, Tech Stack, Lightbox Gallery).
- **Vanilla JS Testimonials Carousel**: Touch/drag enabled carousel with auto-play and dot indicators.
- **Agency Control Center Dashboard**: Protected staff overview dashboard at `/dashboard/` with analytics cards and client inquiry management.
- **Custom Admin Branding**: Customized Django Admin at `/admin/` titled "Vanguard Labs Control Center".