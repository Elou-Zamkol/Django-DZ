from django.db import migrations

def create_categories(apps, schema_editor):
    Category = apps.get_model('news', 'Category')
    
    cats = [
        ('backend', 'Backend'),
        ('frontend', 'Frontend'),
        ('ai', 'AI'),
        ('cyber_security', 'Cyber Security'),
        ('cyber_sport', 'Cyber Sport'),
        ('game_dev', 'Game Development'),
    ]
    
    for slug, name in cats:
        Category.objects.get_or_create(slug=slug, defaults={'name': name})

def remove_categories(apps, schema_editor):
    Category = apps.get_model('news', 'Category')
    Category.objects.all().delete()

class Migration(migrations.Migration):

    dependencies = [
        ('news', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_categories, reverse_code=remove_categories),
    ]
