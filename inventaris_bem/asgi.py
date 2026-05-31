"""
ASGI config for inventaris_bem project.
"""

import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'inventaris_bem.settings')
application = get_asgi_application()
