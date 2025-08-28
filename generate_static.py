import os
import shutil
from pathlib import Path
from django.template.loader import render_to_string
from django.conf import settings

def setup_django():
    import django
    import sys
    
    # Add the project directory to the Python path
    BASE_DIR = Path(__file__).resolve().parent
    sys.path.append(str(BASE_DIR))
    
    # Set up Django environment
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'thinkevents.settings')
    django.setup()

def generate_static_pages():
    # Create output directory
    output_dir = Path('static_site')
    shutil.rmtree(output_dir, ignore_errors=True)
    output_dir.mkdir(exist_ok=True)
    
    # Define the main index file (change this if you want to use a different one)
    main_index = 'index-7.html'
    
    # Get all HTML files in the root directory
    root_dir = Path('.')
    html_files = list(root_dir.glob('*.html'))
    
    # Generate each page
    for html_file in html_files:
        page = html_file.name
        print(f'Processing {page}...')
        
        # For existing HTML files, just copy them
        src_path = html_file
        dst_path = output_dir / page
        shutil.copy2(src_path, dst_path)
        
        # If there's a corresponding template, render it
        template_path = Path('core/templates') / page
        if template_path.exists():
            print(f'  Rendering template: {template_path}')
            context = {}  # Add any context variables your templates expect
            try:
                html_content = render_to_string(f'core/{page}', context)
                with open(dst_path, 'w', encoding='utf-8') as f:
                    f.write(html_content)
                continue  # Skip the rest of the loop if template rendering succeeds
            except Exception as e:
                print(f'  Warning: Could not render template {page}: {str(e)}')
                print('  Using original HTML file instead')
        
        # If we get here, either there was no template or template rendering failed
        # So we'll just copy the original HTML file
        shutil.copy2(src_path, dst_path)
    
    # Create a proper index.html that redirects to the main index file
    print('Creating index.html redirect...')
    with open(output_dir / 'index.html', 'w', encoding='utf-8') as f:
        f.write(f'''<!DOCTYPE html>
<html>
<head>
    <meta http-equiv="refresh" content="0; url={main_index}" />
    <title>Redirecting...</title>
    <script>
        // Fallback in case meta refresh doesn't work
        window.location.href = '{main_index}';
    </script>
</head>
<body>
    <p>If you are not redirected automatically, <a href="{main_index}">click here</a>.</p>
</body>
</html>''')
    
    # Copy static files and assets
    print('Copying static files and assets...')
    copy_dirs = [
        'static',
        'staticfiles',  # Collected static files
        'assets',
        'media'
    ]
    
    for dir_name in copy_dirs:
        src = Path(dir_name)
        if src.exists():
            dst = output_dir / dir_name
            if src.is_dir():
                print(f'  Copying directory: {dir_name}')
                shutil.copytree(src, dst, dirs_exist_ok=True)
            else:
                print(f'  Copying file: {dir_name}')
                shutil.copy2(src, dst)
    
    # Copy .htaccess file
    htaccess_src = Path('static_site/.htaccess')
    if htaccess_src.exists():
        shutil.copy2(htaccess_src, output_dir / '.htaccess')
    
    # Create a simple 404 page if it doesn't exist
    if not (output_dir / '404.html').exists():
        with open(output_dir / '404.html', 'w', encoding='utf-8') as f:
            f.write('''<!DOCTYPE html>
<html>
<head>
    <title>Page Not Found</title>
    <style>
        body { font-family: Arial, sans-serif; text-align: center; padding: 50px; }
        h1 { font-size: 50px; }
        p { font-size: 20px; }
        a { color: #4169E1; text-decoration: none; }
    </style>
</head>
<body>
    <h1>404</h1>
    <h2>Page Not Found</h2>
    <p>Sorry, the page you are looking for does not exist.</p>
    <p><a href="/">Return to Homepage</a></p>
</body>
</html>''')
    
    print(f'Static site generated in {output_dir}/')

if __name__ == '__main__':
    setup_django()
    generate_static_pages()
