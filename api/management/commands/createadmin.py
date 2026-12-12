import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError

from api.models import Category


class Command(BaseCommand):
    help = "Create or securely update the Django admin account and seed default categories."

    def handle(self, *args, **options):
        password = os.environ.get("ADMIN_PASSWORD")
        if not password:
            raise CommandError(
                "ADMIN_PASSWORD is not configured. Refusing to create or reset the admin account."
            )

        username = os.environ.get("DJANGO_SUPERUSER_USERNAME", "admin")
        User = get_user_model()

        user, created = User.objects.get_or_create(username=username)
        user.email = os.environ.get(
            "DJANGO_SUPERUSER_EMAIL",
            user.email or "admin@example.com",
        )
        user.is_staff = True
        user.is_superuser = True
        user.is_active = True
        user.set_password(password)
        user.save()

        status = "created" if created else "updated"
        self.stdout.write(
            self.style.SUCCESS(
                f"Admin account '{username}' {status}; active staff/superuser flags verified."
            )
        )

        for category_name in ("Softwares", "Games", "Movies", "E-book"):
            _, category_created = Category.objects.get_or_create(name=category_name)
            if category_created:
                self.stdout.write(
                    self.style.SUCCESS(f"Default category '{category_name}' created.")
                )
