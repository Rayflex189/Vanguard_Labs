import datetime
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from core.models import SiteSettings, CompanyStats, FAQ
from portfolio.models import Category, Technology, Project
from services.models import Service
from team.models import TeamMember
from testimonials.models import Testimonial
from blog.models import BlogPost, BlogCategory, Tag
from proposals.models import Proposal
from project_management.models import Task, Milestone, Sprint
from crm.models import Lead, Company

User = get_user_model()

class Command(BaseCommand):
    help = 'Seeds initial realistic agency data for Vanguard Labs (Phase 1 & Phase 2)'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting Vanguard Labs enterprise data seeding...'))

        # 1. Superuser & Custom Role Accounts
        admin_user, created = User.objects.get_or_create(
            email='admin@vanguardlabs.io',
            defaults={
                'username': 'admin',
                'first_name': 'Isaiah',
                'last_name': 'Vance',
                'role': 'super_admin',
                'is_staff': True,
                'is_superuser': True,
            }
        )
        if created:
            admin_user.set_password('password')
            admin_user.save()
            self.stdout.write(self.style.SUCCESS('Created admin superuser (admin@vanguardlabs.io / password)'))
        else:
            admin_user.set_password('password')
            admin_user.save()
            self.stdout.write(self.style.SUCCESS('Updated admin superuser password to "password"'))


        client_user, _ = User.objects.get_or_create(
            email='client@aetherium.com',
            defaults={
                'username': 'aetherium_client',
                'first_name': 'Alexander',
                'last_name': 'Sterling',
                'company': 'Aetherium Global Inc.',
                'role': 'client',
            }
        )
        if _:
            client_user.set_password('client123')
            client_user.save()

        dev_user, _ = User.objects.get_or_create(
            email='dev@vanguardlabs.io',
            defaults={
                'username': 'marcus_dev',
                'first_name': 'Marcus',
                'last_name': 'Chen',
                'role': 'developer',
                'is_staff': True,
            }
        )
        if _:
            dev_user.set_password('dev123')
            dev_user.save()

        # 2. Site Settings
        SiteSettings.objects.get_or_create(
            id=1,
            defaults={
                'site_title': 'Vanguard Labs',
                'tagline': "Building Tomorrow's Digital Experiences.",
                'company_description': 'Vanguard Labs is an elite digital engineering & software design consultancy. We architect state-of-the-art Web Applications, AI Systems, LMS Platforms, CBT Solutions, and Enterprise Cloud Infrastructure.',
                'hero_heading': "Architecting Tomorrow's Digital Standard",
                'hero_subheading': 'We fuse advanced software craftsmanship, generative AI models, and futuristic UI design to construct category-defining digital products.',
                'mission': 'To engineer scalable, resilient, and visually captivating software systems that give our global clients an overwhelming competitive edge.',
                'vision': 'To set the absolute benchmark for modern full-stack web engineering, human-AI interaction design, and cloud software excellence.',
                'contact_email': 'hello@vanguardlabs.io',
                'contact_phone': '+1 (800) 555-VANGUARD',
                'address': '100 Innovation Parkway, Suite 700, San Francisco, CA 94105',
                'github_url': 'https://github.com/vanguard-labs',
                'linkedin_url': 'https://linkedin.com/company/vanguard-labs',
                'twitter_url': 'https://twitter.com/vanguardlabs',
                'instagram_url': 'https://instagram.com/vanguardlabs',
            }
        )

        # 3. Company Stats
        stats_data = [
            {'label': 'Projects Completed', 'value': 120, 'suffix': '+', 'icon': 'code', 'order': 1},
            {'label': 'Clients Served', 'value': 45, 'suffix': '+', 'icon': 'users', 'order': 2},
            {'label': 'Years Experience', 'value': 8, 'suffix': ' Yrs', 'icon': 'calendar', 'order': 3},
            {'label': 'Technologies Mastered', 'value': 25, 'suffix': '+', 'icon': 'cpu', 'order': 4},
        ]
        for s in stats_data:
            CompanyStats.objects.get_or_create(label=s['label'], defaults=s)

        # 4. Categories & Technologies
        cats_data = [
            {'name': 'Web', 'description': 'Full-stack web applications & SaaS platforms'},
            {'name': 'AI', 'description': 'Artificial intelligence & machine learning integrations'},
            {'name': 'LMS', 'description': 'Learning Management Systems & E-Learning'},
            {'name': 'CBT', 'description': 'Computer-Based Testing & Exam Engines'},
            {'name': 'UI/UX', 'description': 'Digital product design & design systems'},
            {'name': 'Mobile', 'description': 'iOS, Android & Cross-platform apps'},
            {'name': 'Branding', 'description': 'Visual identity & design strategy'},
        ]
        cat_objs = {}
        for c in cats_data:
            cat_obj, _ = Category.objects.get_or_create(name=c['name'], defaults=c)
            cat_objs[c['name']] = cat_obj

        techs_data = [
            {'name': 'Python', 'category': 'Backend'},
            {'name': 'Django', 'category': 'Backend'},
            {'name': 'PostgreSQL', 'category': 'Database'},
            {'name': 'Docker', 'category': 'Cloud'},
            {'name': 'AWS', 'category': 'Cloud'},
            {'name': 'GitHub', 'category': 'Cloud'},
            {'name': 'JavaScript', 'category': 'Frontend'},
            {'name': 'Tailwind CSS', 'category': 'Frontend'},
            {'name': 'HTML5', 'category': 'Frontend'},
            {'name': 'CSS3', 'category': 'Frontend'},
            {'name': 'REST API', 'category': 'Backend'},
            {'name': 'Redis', 'category': 'Database'},
            {'name': 'PyTorch', 'category': 'AI'},
            {'name': 'React Native', 'category': 'Mobile'},
        ]
        tech_objs = {}
        for t in techs_data:
            tech_obj, _ = Technology.objects.get_or_create(name=t['name'], defaults=t)
            tech_objs[t['name']] = tech_obj

        # 5. Services
        services_data = [
            {
                'title': 'Web Development',
                'short_description': 'High-performance, secure Django & modern frontend applications engineered for extreme scalability.',
                'full_description': 'We build custom web systems with clean architecture, sub-second latency, robust REST APIs, and responsive design systems. Designed for enterprise scalability and WhiteNoise deployment readiness.',
                'icon_name': 'code-bracket',
                'features': "Custom Django Architecture\nPostgreSQL Optimization\nRESTful API Design\nResponsive Mobile-First UI\nWhiteNoise & CDN Integration",
                'order': 1
            },
            {
                'title': 'LMS Development',
                'short_description': 'Interactive Learning Management Systems with live course tracking, quizzes, and automated certification.',
                'full_description': 'Empower your institution or corporation with an immersive learning platform. Features course authoring, video streaming, student progress dashboards, and automated grading engines.',
                'icon_name': 'academic-cap',
                'features': "Student Progress Analytics\nSCORM & xAPI Compliance\nInteractive Quiz Engine\nAutomated Certificate Generation\nVideo Transcoding & Streaming",
                'order': 2
            },
            {
                'title': 'CBT Systems',
                'short_description': 'Ultra-secure Computer-Based Testing engines with anti-cheat monitoring and real-time result analytics.',
                'full_description': 'High-throughput assessment platforms designed for high-stakes certification and academic examinations. Built with offline redundancy and instant automated scoring.',
                'icon_name': 'clipboard-document-check',
                'features': "Anti-Proctoring Security\nRandomized Question Pools\nReal-time Instant Grading\nHigh-Concurrency Load Resilience\nDetailed Student Performance Metrics",
                'order': 3
            },
            {
                'title': 'UI/UX Design',
                'short_description': 'Futuristic, glassmorphic UI systems and user research for web and mobile products.',
                'full_description': 'Creating user-centric digital experiences with deep accessibility, sleek dark aesthetics, custom micro-interactions, and visual storytelling.',
                'icon_name': 'paint-brush',
                'features': "User Journey Mapping\nFigma Component Design Systems\nCustom Animations & Interactions\nAccessibility Compliance (WCAG 2.1)\nInteractive Clickable Prototypes",
                'order': 4
            },
            {
                'title': 'AI Integration',
                'short_description': 'Custom LLMs, RAG pipelines, predictive analytics, and automated decision engines embedded in your app.',
                'full_description': 'Supercharge your business software with custom artificial intelligence models, semantic search, document processing, and conversational agents.',
                'icon_name': 'cpu-chip',
                'features': "Generative AI & LLM Fine-tuning\nRetrieval-Augmented Generation (RAG)\nCustom Vector Database Search\nAutomated Workflow Intelligence\nPredictive Machine Learning Pipelines",
                'order': 5
            },
            {
                'title': 'Brand Identity',
                'short_description': 'Comprehensive visual branding, typography systems, and digital agency storytelling.',
                'full_description': 'Crafting memorable visual brands for technology startups and visionaries. From logo mark creation to interactive brand style guides.',
                'icon_name': 'sparkles',
                'features': "Logo & Mark Design\nColor Palette & Typography System\nBrand Strategy & Messaging\nMarketing Asset Creation\nDigital Brand Book Guidelines",
                'order': 6
            },
        ]
        for s in services_data:
            Service.objects.get_or_create(title=s['title'], defaults=s)

        # 6. Projects & Case Studies
        projects_data = [
            {
                'title': 'Nexus AI Enterprise Engine',
                'category': cat_objs['AI'],
                'client': 'Aetherium Global Inc.',
                'short_description': 'An enterprise-wide RAG and generative AI system with semantic search and real-time document analysis.',
                'description': 'Nexus AI is a cutting-edge artificial intelligence platform enabling enterprise teams to query millions of internal financial and technical documents in milliseconds.',
                'project_duration': '4 Months',
                'is_featured': True,
                'order': 1,
                'problem_statement': 'Aetherium Global struggled with fragmented knowledge bases across 14 international offices, causing research delays of up to 48 hours for complex technical audits.',
                'solution': 'Architected a custom Django backend integrating PyTorch vector embeddings, Redis cache, and PostgreSQL with pgvector for instant semantic document querying.',
                'results': '99.4% query accuracy, reduced audit document retrieval time from 48 hours to 1.2 seconds, saved $1.4M annually in operational overhead.',
                'techs': ['Python', 'Django', 'PyTorch', 'PostgreSQL', 'Redis', 'Docker', 'AWS', 'Tailwind CSS']
            },
            {
                'title': 'OmniLearn Global LMS Platform',
                'category': cat_objs['LMS'],
                'client': 'Aura Academy Network',
                'short_description': 'Next-generation Learning Management System serving 150,000+ active students with adaptive testing.',
                'description': 'OmniLearn is a custom LMS built for high engagement, featuring interactive video streaming, automated grading, live discussion forums, and gamified achievements.',
                'project_duration': '5 Months',
                'is_featured': True,
                'order': 2,
                'problem_statement': 'Legacy LMS platforms failed to handle spike loads during global exam sessions, resulting in frequent site crashes and poor video playback.',
                'solution': 'Engineered a Django 5.x platform paired with WhiteNoise static delivery, AWS CloudFront video distribution, and PostgreSQL database partitioning.',
                'results': '150,000 active students hosted seamlessly, zero downtime during national exams, 40% increase in course completion rate.',
                'techs': ['Python', 'Django', 'PostgreSQL', 'Redis', 'HTML5', 'Tailwind CSS', 'AWS', 'JavaScript']
            },
            {
                'title': 'Aegis Exam CBT Security Suite',
                'category': cat_objs['CBT'],
                'client': 'National Certification Board',
                'short_description': 'High-security Computer-Based Testing engine featuring randomized question banks and instant scoring.',
                'description': 'Aegis Exam is an enterprise assessment engine designed for proctored certification exams with strict timing controls, randomized question orders, and automated grading.',
                'project_duration': '3 Months',
                'is_featured': True,
                'order': 3,
                'problem_statement': 'Paper-based certification exams cost over $500,000 per testing cycle and suffered from exam leak risks and multi-week grading delays.',
                'solution': 'Developed a resilient Django app with offline state caching in Vanilla JS, instant server synchronization, and anti-fraud browser event tracking.',
                'results': 'Over 80,000 candidates tested with 100% data integrity, automated scoring cut certificate issuing time from 3 weeks to 3 seconds.',
                'techs': ['Python', 'Django', 'JavaScript', 'HTML5', 'CSS3', 'PostgreSQL', 'Docker']
            },
        ]

        proj_objs = {}
        for p_data in projects_data:
            tech_names = p_data.pop('techs')
            project, created = Project.objects.get_or_create(title=p_data['title'], defaults=p_data)
            for tname in tech_names:
                if tname in tech_objs:
                    project.technologies.add(tech_objs[tname])
            project.save()
            proj_objs[p_data['title']] = project

        # 7. Proposals (Phase 2)
        proposals_data = [
            {
                'title': 'Enterprise RAG Knowledge Engine Expansion',
                'company': 'Aetherium Global Inc.',
                'client_name': 'Alexander Sterling',
                'client_email': 'client@aetherium.com',
                'project': proj_objs.get('Nexus AI Enterprise Engine'),
                'cover_headline': 'Architectural Proposal for Multi-Modal Vector Embeddings',
                'scope_of_work': '1. Multi-modal PDF & Image OCR ingestion\n2. Real-time WebSocket streaming token responses\n3. High-concurrency Redis cluster setup',
                'timeline_weeks': 6,
                'deliverables': "Multi-modal RAG Ingestion Pipeline\nWebSocket Streaming Server\nAutomated Security Audit Report",
                'total_cost': 35000.00,
                'status': 'approved',
            },
            {
                'title': 'OmniLearn Mobile Native Sync Suite',
                'company': 'Aura Academy Network',
                'client_name': 'Sarah Jenkins',
                'client_email': 'sarah@auraacademy.edu',
                'project': proj_objs.get('OmniLearn Global LMS Platform'),
                'cover_headline': 'iOS & Android Offline Syncing Architecture',
                'scope_of_work': '1. Offline SQLite caching on device\n2. Background video chunk download engine\n3. Biometric student authentication',
                'timeline_weeks': 8,
                'deliverables': "React Native iOS & Android Apps\nOffline Sync API endpoints\nApp Store Deployment Guidelines",
                'total_cost': 42000.00,
                'status': 'pending',
            },
        ]
        for prop in proposals_data:
            Proposal.objects.get_or_create(title=prop['title'], defaults=prop)

        # 8. Project Tasks & Kanban Data (Phase 2)
        nexus_proj = proj_objs.get('Nexus AI Enterprise Engine')
        if nexus_proj:
            tasks_data = [
                {'title': 'Configure pgvector extension on PostgreSQL', 'project': nexus_proj, 'status': 'completed', 'priority': 'high', 'assigned_to': dev_user},
                {'title': 'Build WebSocket streaming endpoint for AI tokens', 'project': nexus_proj, 'status': 'in_progress', 'priority': 'urgent', 'assigned_to': dev_user},
                {'title': 'Implement WhiteNoise Brotli caching headers', 'project': nexus_proj, 'status': 'in_review', 'priority': 'medium', 'assigned_to': dev_user},
                {'title': 'Conduct penetration audit on JWT authentication', 'project': nexus_proj, 'status': 'todo', 'priority': 'high', 'assigned_to': admin_user},
            ]
            for t in tasks_data:
                Task.objects.get_or_create(title=t['title'], project=t['project'], defaults=t)

        # 9. CRM Leads (Phase 2)
        comp, _ = Company.objects.get_or_create(name='Starlight Financial', domain='starlightfin.com')
        Lead.objects.get_or_create(
            name='Elena Vance',
            email='elena@starlightfin.com',
            company=comp,
            company_name='Starlight Financial',
            defaults={
                'source': 'website',
                'status': 'proposal_sent',
                'estimated_value': 55000.00,
                'lead_score': 85,
                'notes': 'Requested custom Django banking portal with biometrics.'
            }
        )

        # 10. Team Members & Testimonials
        TeamMember.objects.get_or_create(
            name='Dr. Isaiah Vance',
            defaults={
                'role': 'Founder & Chief Architect',
                'bio': '12+ years of experience engineering distributed backend systems, AI architectures, and high-concurrency cloud software.',
                'skills': 'Python, Django, PostgreSQL, Distributed Systems, AI Engineering, Software Architecture',
                'experience_years': 12,
            }
        )

        Testimonial.objects.get_or_create(
            client_name='Alexander Sterling',
            defaults={
                'client_title': 'Chief Technology Officer',
                'company': 'Aetherium Global',
                'review': 'Vanguard Labs delivered an AI knowledge engine that fundamentally transformed our enterprise. Their mastery of Django, vector search, and sleek UI is peerless.',
                'rating': 5,
            }
        )

        # 11. Blog Posts
        blog_cat, _ = BlogCategory.objects.get_or_create(name='Engineering & Code')
        BlogPost.objects.get_or_create(
            title='Mastering High-Performance Static Assets in Django 5 with WhiteNoise',
            defaults={
                'category': blog_cat,
                'excerpt': 'Learn how to configure Django 5.x and WhiteNoise with Brotli compression for sub-second page loads without relying on complex external infrastructure.',
                'content': '# Mastering High-Performance Static Assets in Django 5 with WhiteNoise\n\nWhiteNoise compresses static assets during `collectstatic`.',
                'status': 'published',
                'author': admin_user
            }
        )

        # 12. FAQs
        FAQ.objects.get_or_create(
            question='What services does Vanguard Labs specialize in?',
            defaults={
                'answer': 'We specialize in full-stack Django web development, custom LMS platforms, high-security CBT exam engines, AI & RAG integration, futuristic UI/UX design, mobile applications, and cloud DevOps.',
                'category': 'general',
            }
        )

        self.stdout.write(self.style.SUCCESS('Successfully seeded all Vanguard Labs Phase 1 & Phase 2 enterprise data!'))
