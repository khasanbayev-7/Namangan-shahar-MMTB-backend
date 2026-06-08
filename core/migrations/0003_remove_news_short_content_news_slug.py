# core/migrations/0003_remove_news_short_content_news_slug.py faylini oching
# va shunday o'zgartiring:

# MUAMMO: slug unique=True bilan bir zumda qo'shilmoqda,
# lekin mavjud qatorlarda slug bo'sh — unique index yaratilmaydi.

# YECHIM: migrations/0003_... faylini quyidagicha 3 bosqichga bo'ling:

from django.db import migrations, models
import django.utils.text


def generate_slugs(apps, schema_editor):
    """Mavjud newslar uchun slug yaratadi."""
    News = apps.get_model('core', 'News')
    for news in News.objects.all():
        base = django.utils.text.slugify(news.title) or f"news-{news.id}"
        slug = base
        counter = 1
        while News.objects.filter(slug=slug).exclude(pk=news.pk).exists():
            slug = f"{base}-{counter}"
            counter += 1
        news.slug = slug
        news.save(update_fields=['slug'])


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0002_rename_short_description_news_short_content_and_more'),  # <-- oldingi migration nomini yozing
    ]

    operations = [
        # 1-qadam: slug maydonini NULL va unique=False bilan qo'sh
        migrations.AddField(
            model_name='news',
            name='slug',
            field=models.SlugField(max_length=255, null=True, blank=True, unique=False),
        ),
        # 2-qadam: mavjud qatorlarga slug qiymat bering
        migrations.RunPython(generate_slugs, migrations.RunPython.noop),
        # 3-qadam: endi unique=True va null=False qiling
        migrations.AlterField(
            model_name='news',
            name='slug',
            field=models.SlugField(max_length=255, unique=True),
        ),
    ]