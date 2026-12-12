import os
import django

# Initialize Django environment
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
django.setup()

from django.contrib.auth import get_user_model

password = os.environ.get("ADMIN_PASSWORD")

if not password:
    print("ADMIN_PASSWORD is not set; skipping admin password reset.")
else:
    User = get_user_model()
    username = "admin"

    try:
        user = User.objects.get(username=username)
        user.set_password(password)
        user.is_staff = True
        user.is_superuser = True
        user.save()
        print(f"Successfully updated password for existing user: {username}")
    except User.DoesNotExist:
        User.objects.create_superuser(
            username=username,
            email="admin@example.com",
            password=password,
        )
        print(f"Successfully created superuser: {username}")
