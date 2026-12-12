"""Compatibility entry point for Render's existing build command.

The actual admin provisioning logic lives in the discoverable Django
management command api.management.commands.createadmin.
"""
import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")

import django

django.setup()

from django.core.management import call_command

call_command("createadmin")
