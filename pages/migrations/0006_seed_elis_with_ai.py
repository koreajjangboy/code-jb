from django.db import migrations


PROJECT = {
    "name": "elis_with_AI",
    "description": (
        "elis_with_AI is a RAG system for Korean local ordinances. "
        "It indexes them clause by clause and answers questions with hybrid search, "
        "citing the exact source articles."
    ),
    "technologies": "Python, FastAPI, Streamlit, PostgreSQL (pgvector), Claude API, Upstage Solar, Kiwi",
    "project_url": "",
    "github_url": "https://github.com/koreajjangboy/elis_with_AI",
    "display_order": 4,
    "is_published": True,
}


def seed_project(apps, schema_editor):
    Project = apps.get_model("pages", "Project")
    defaults = {key: value for key, value in PROJECT.items() if key != "name"}
    Project.objects.update_or_create(name=PROJECT["name"], defaults=defaults)


def unseed_project(apps, schema_editor):
    Project = apps.get_model("pages", "Project")
    Project.objects.filter(name=PROJECT["name"]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("pages", "0005_seed_advertisement_video_generator"),
    ]

    operations = [
        migrations.RunPython(seed_project, unseed_project),
    ]
