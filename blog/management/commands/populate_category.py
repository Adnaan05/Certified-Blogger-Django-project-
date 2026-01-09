from django.core.management.base import BaseCommand
from blog.models import Category

class Command(BaseCommand):
    help = "this command declares Category"
    def handle(self, *args, **options):
        Category.objects.all().delete()
        categories = ['technology', 'music', 'sports', 'automobile', 'education']
        for category in categories:
            Category.objects.create(name = category)
        self.stdout.write(self.style.SUCCESS("Insertion Complete!"))