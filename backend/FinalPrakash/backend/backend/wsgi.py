"""
WSGI config for backend project.
"""

import os

#  FORCE PyMySQL + FIX VERSION CHECK (VERY IMPORTANT)
import pymysql
pymysql.install_as_MySQLdb()
import MySQLdb
MySQLdb.version_info = (2, 2, 7, "final", 0)

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')

application = get_wsgi_application()
