# Think Events - Uganda's Premier Event Management Firm

A Django web application for Think Events, a Ugandan event management company specializing in corporate events, weddings, and private celebrations.

## Project Overview

This Django project was converted from a static HTML template (index-7.html) and has been fully rebranded for Think Events Uganda. The website features:

- Professional event management services
- Ugandan localization with proper contact information
- Responsive design optimized for mobile and desktop
- Clean, modern interface suitable for the Ugandan market

## Project Structure

```
thinkeventsug/
├── manage.py
├── requirements.txt
├── README.md
├── thinkevents/           # Django project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── core/                  # Main Django app
│   ├── static/           # Static files
│   │   ├── css/         # CSS files
│   │   ├── js/          # JavaScript files
│   │   └── images/      # Images and media
│   ├── templates/       # HTML templates
│   │   ├── base.html    # Base template with header/footer
│   │   └── index.html   # Homepage template
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── apps.py
└── assets/              # Original template assets (can be removed after migration)
```

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

2. Apply database migrations:
   ```bash
   python manage.py migrate
   ```

3. Create a superuser (optional):
   ```bash
   python manage.py createsuperuser
   ```

4. Run the development server:
   ```bash
   python manage.py runserver
   ```

5. Open your web browser and navigate to `http://127.0.0.1:8000/`

## Features

### Implemented
- ✅ Django project structure
- ✅ Static files organization (CSS, JS, Images)
- ✅ Template inheritance with base.html
- ✅ Homepage with Think Events branding
- ✅ Ugandan localization (timezone, contact info)
- ✅ Responsive design
- ✅ Professional event management content

### Contact Information
- **Company**: Think Events Uganda
- **Phone**: +256 787 117 865
- **Email**: info@thinkevents.ug
- **Location**: Kampala, Uganda
- **Timezone**: Africa/Kampala

## Services Offered

1. **Corporate Events & Conferences**
   - Executive meetings
   - Large-scale conferences
   - Professional networking events

2. **Wedding Planning & Coordination**
   - Intimate ceremonies
   - Grand celebrations
   - Complete wedding coordination

3. **Private Parties & Celebrations**
   - Birthday parties
   - Anniversary celebrations
   - Custom private events

## Development Notes

- The project uses Django 5.2.5
- Static files are served from `core/static/`
- Templates use Django's template inheritance
- All asset paths have been converted to use `{% static %}` tags
- The design maintains the original template's professional appearance
- Content has been localized for the Ugandan market

## Deployment

For production deployment:

1. Set `DEBUG = False` in settings.py
2. Configure `ALLOWED_HOSTS` in settings.py
3. Set up a proper database (PostgreSQL recommended)
4. Configure static file serving with a web server
5. Set up proper security settings

## License

This project is for Think Events Uganda. All rights reserved.
