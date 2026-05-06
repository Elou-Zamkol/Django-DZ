from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from news.models import Category, UserProfile


class Command(BaseCommand):
    def handle(self, *args, **options):
        categories_data = [
            ('backend', 'Backend'),
            ('frontend', 'Frontend'),
            ('ai', 'AI'),
            ('cyber_security', 'Cyber Security'),
            ('cyber_sport', 'Cyber Sport'),
            ('game_dev', 'Game Development'),
        ]

        for slug, name in categories_data:
            Category.objects.get_or_create(slug=slug, defaults={'name': slug})

        if not User.objects.filter(username='admin').exists():
            user = User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            UserProfile.objects.get_or_create(user=user, defaults={'role': 'superadmin'})
            self.stdout.write('Created superuser: admin / admin123')
        
        self.stdout.write('Initialization complete')
