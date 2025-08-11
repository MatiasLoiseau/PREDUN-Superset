import os

# Superset Metadata Database Configuration (Internal PostgreSQL)
SUPERSET_DATABASE_DB = os.environ.get("SUPERSET_DATABASE_DB", "superset")
SUPERSET_DATABASE_HOST = os.environ.get("SUPERSET_DATABASE_HOST", "superset-db")
SUPERSET_DATABASE_PASSWORD = os.environ.get("SUPERSET_DATABASE_PASSWORD", "superset")
SUPERSET_DATABASE_USER = os.environ.get("SUPERSET_DATABASE_USER", "superset")
SUPERSET_DATABASE_PORT = os.environ.get("SUPERSET_DATABASE_PORT", "5432")

# Data Source Database Configuration (External PREDUN PostgreSQL)
DATA_DATABASE_DB = os.environ.get("DATA_DATABASE_DB", "postgres")
DATA_DATABASE_HOST = os.environ.get("DATA_DATABASE_HOST", "host.docker.internal")
DATA_DATABASE_PASSWORD = os.environ.get("DATA_DATABASE_PASSWORD", "siu")
DATA_DATABASE_USER = os.environ.get("DATA_DATABASE_USER", "siu")
DATA_DATABASE_PORT = os.environ.get("DATA_DATABASE_PORT", "5432")

# Superset Metadata Database URI (for Superset's internal tables)
SQLALCHEMY_DATABASE_URI = f"postgresql://{SUPERSET_DATABASE_USER}:{SUPERSET_DATABASE_PASSWORD}@{SUPERSET_DATABASE_HOST}:{SUPERSET_DATABASE_PORT}/{SUPERSET_DATABASE_DB}"

# Redis Configuration for caching and celery broker
REDIS_HOST = os.environ.get("REDIS_HOST", "redis")
REDIS_PORT = os.environ.get("REDIS_PORT", "6379")

# Cache Configuration
CACHE_CONFIG = {
    "CACHE_TYPE": "RedisCache",
    "CACHE_DEFAULT_TIMEOUT": 300,
    "CACHE_KEY_PREFIX": "superset_",
    "CACHE_REDIS_HOST": REDIS_HOST,
    "CACHE_REDIS_PORT": REDIS_PORT,
    "CACHE_REDIS_DB": 1,
    "CACHE_REDIS_URL": f"redis://{REDIS_HOST}:{REDIS_PORT}/1"
}

# Celery Configuration (for async queries and reports)
class CeleryConfig:
    broker_url = f"redis://{REDIS_HOST}:{REDIS_PORT}/0"
    imports = ("superset.sql_lab",)
    result_backend = f"redis://{REDIS_HOST}:{REDIS_PORT}/0"
    worker_prefetch_multiplier = 1
    task_acks_late = False
    task_annotations = {
        'sql_lab.get_sql_results': {
            'rate_limit': '100/s',
        },
    }

CELERY_CONFIG = CeleryConfig

# Security Configuration
SECRET_KEY = os.environ.get("SUPERSET_SECRET_KEY", "your-secret-key-here")
WTF_CSRF_ENABLED = True
WTF_CSRF_TIME_LIMIT = None

# Feature Flags
FEATURE_FLAGS = {
    "ALERT_REPORTS": True,
    "DASHBOARD_FILTERS_EXPERIMENTAL": True,
    "DASHBOARD_NATIVE_FILTERS": True,
    "DASHBOARD_NATIVE_FILTERS_SET": True,
    "ENABLE_TEMPLATE_PROCESSING": True,
    "LISTVIEWS_DEFAULT_CARD_VIEW": True,
    "THUMBNAILS": True,
    "THUMBNAILS_SQLLA_LISTENERS": True,
    "DRILL_TO_DETAIL": True,
    "DRILL_BY": True,
    "DATAPANEL_CLOSED_BY_DEFAULT": True,
    "HORIZONTAL_FILTER_BAR": True,
}

# Email Configuration (optional)
# SMTP_HOST = "localhost"
# SMTP_STARTTLS = True
# SMTP_SSL = False
# SMTP_USER = "superset"
# SMTP_PORT = 25
# SMTP_PASSWORD = "superset"
# SMTP_MAIL_FROM = "superset@superset.com"

# Languages Configuration
LANGUAGES = {
    'en': {'flag': 'us', 'name': 'English'},
    'es': {'flag': 'es', 'name': 'Spanish'},
}

# Logging Configuration
ENABLE_TIME_ROTATE = True
TIME_ROTATE_LOG_LEVEL = "DEBUG"

# Row limit for SQL Lab
DEFAULT_SQLLAB_LIMIT = 5000
SUPERSET_WORKERS = 4

# Dashboard and chart configuration
SUPERSET_WEBSERVER_TIMEOUT = 60
SUPERSET_DASHBOARD_POSITION_DATA_LIMIT = 65535
CUSTOM_SECURITY_MANAGER = None

# Allow for iframe embedding
HTTP_HEADERS = {
    'X-Frame-Options': 'ALLOWALL'
}

# Optional: Custom CSS
# EXTRA_CATEGORICAL_COLOR_SCHEMES = [
#     {
#         "id": "predun_colors",
#         "description": "PREDUN Color Palette",
#         "colors": [
#             "#FF5733", "#33AFFF", "#33FF57", "#FF33AF",
#             "#AF33FF", "#FFAF33", "#33FFAF", "#5733FF"
#         ]
#     }
# ]

# Data source configuration
# This will automatically be available for connecting to your PostgreSQL database
PREFERRED_DATABASES = [
    "PostgreSQL",
    "MySQL",
    "SQLite"
]

# Public role permissions (optional)
PUBLIC_ROLE_LIKE = "Gamma"

# Query timeout
SQLLAB_TIMEOUT = 300
SQLLAB_VALIDATION_TIMEOUT = 10

# Async query configuration
SQLLAB_ASYNC_TIME_LIMIT_SEC = 300

# Enable CSV upload to database
CSV_TO_HIVE_UPLOAD_S3_BUCKET = None

# Optional: Custom color palettes and themes
# THEME_OVERRIDES = {
#     "borderRadius": 4,
#     "colors": {
#         "primary": {
#             "base": "#20A7C9",
#         },
#         "secondary": {
#             "base": "#444E7C",
#         }
#     }
# }

# Optional: Enable Slack alerts
# SLACK_API_TOKEN = os.environ.get("SLACK_API_TOKEN")

# Enable CORS (if needed)
ENABLE_CORS = False
