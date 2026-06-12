from django.core.management.base import BaseCommand

from room.models import Room


class Command(BaseCommand):
    help = 'Seed the database with starter chat rooms.'

    def handle(self, *args, **options):
        rooms = [
            {'name': 'General', 'slug': 'general'},
            {'name': 'Django Help', 'slug': 'django-help'},
            {'name': 'Random', 'slug': 'random'},
        ]

        created_count = 0
        for room in rooms:
            _, created = Room.objects.update_or_create(
                slug=room['slug'],
                defaults={'name': room['name']},
            )
            created_count += int(created)

        self.stdout.write(
            self.style.SUCCESS(
                f'Seeded {len(rooms)} rooms ({created_count} created, {len(rooms) - created_count} updated).'
            )
        )
