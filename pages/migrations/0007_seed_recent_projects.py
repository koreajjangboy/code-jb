from django.db import migrations


PROJECTS = [
    {
        "name": "NextBook",
        "description": (
            "NextBook is an event-driven library assistant agent. "
            "It watches for new arrivals, available holds, and due dates, "
            "and notifies you only when a book matches your interests."
        ),
        "technologies": "Python, LangChain Deep Agents, Streamlit, PostgreSQL, OpenAI API",
        "project_url": "https://nextbook.code-jb.dev",
        "github_url": "https://github.com/koreajjangboy/nextbook",
        "display_order": 5,
        "is_published": True,
    },
    {
        "name": "JB WorkPlace",
        "description": (
            "JB WorkPlace is a local web app for running Claude Code across projects. "
            "It assigns tasks, streams progress live, tracks usage and cost, "
            "and lets me review diffs before committing."
        ),
        "technologies": "Python, FastAPI, PostgreSQL, React, Claude Code",
        "project_url": "",
        "github_url": "https://github.com/koreajjangboy/JB_WorkPlace",
        "display_order": 6,
        "is_published": True,
    },
    {
        "name": "AX News",
        "description": (
            "AX News collects AI news from RSS feeds, lets an admin review it, "
            "and sends each subscriber a personalized KakaoTalk briefing at their chosen time."
        ),
        "technologies": "TypeScript, Next.js, PostgreSQL, Drizzle ORM, Kakao API",
        "project_url": "https://news.code-jb.dev",
        "github_url": "",
        "display_order": 7,
        "is_published": True,
    },
    {
        "name": "JangSawat",
        "description": (
            "JangSawat helps small businesses in Jeju understand their neighborhood, "
            "turning public tourism spending data into clear insights and next steps."
        ),
        "technologies": "TypeScript, Next.js, React, Tailwind CSS, Zustand",
        "project_url": "https://jangsawat.code-jb.dev",
        "github_url": "",
        "display_order": 8,
        "is_published": True,
    },
]


def seed_projects(apps, schema_editor):
    Project = apps.get_model("pages", "Project")
    for data in PROJECTS:
        defaults = {key: value for key, value in data.items() if key != "name"}
        Project.objects.update_or_create(name=data["name"], defaults=defaults)


def unseed_projects(apps, schema_editor):
    Project = apps.get_model("pages", "Project")
    Project.objects.filter(name__in=[data["name"] for data in PROJECTS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("pages", "0006_seed_elis_with_ai"),
    ]

    operations = [
        migrations.RunPython(seed_projects, unseed_projects),
    ]
