"""
WSGI config for inventaris_bem project.
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'inventaris_bem.settings')
application = get_wsgi_application()
