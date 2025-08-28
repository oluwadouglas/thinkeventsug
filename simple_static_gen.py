import os
import shutil
import re
from pathlib import Path

def process_template(template_path, output_path):
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Fix static paths
        content = re.sub(
            r'\{\%\s*static\s+["\']([^"\']+)["\']\s*%\}',
            lambda m: f'/static/{m.group(1)}',
            content
        )
        
        # Fix URL tags
        content = re.sub(
            r'\{\%\s*url\s+[\'"]([^\'"]+)[\'"](?:\s+[^%]+)?%\}',
            lambda m: f'/{m.group(1)}.html',
            content
        )
        
        # Remove other template tags
        content = re.sub(r'\{\%[^%]+%\}', '', content)
        
        # Create output directory if it doesn't exist
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Write the processed file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
            
        print(f"Processed: {template_path} -> {output_path}")
        return True
        
    except Exception as e:
        print(f"Error processing {template_path}: {str(e)}")
        return False

def copy_static_files(static_dirs, output_dir):
    for static_dir in static_dirs:
        if static_dir.exists():
            dest_dir = output_dir / 'static'
            print(f"Copying static files from {static_dir} to {dest_dir}")
            
            # Copy all files and maintain directory structure
            for item in static_dir.rglob('*'):
                if item.is_file():
                    rel_path = item.relative_to(static_dir)
                    dest_path = dest_dir / rel_path
                    dest_path.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(item, dest_path)

def create_htaccess(output_dir):
    htaccess_content = """# Enable URL rewriting
RewriteEngine On

# Remove .html extension
RewriteCond %{REQUEST_FILENAME} !-d
RewriteCond %{REQUEST_FILENAME}.html -f
RewriteRule ^(.*)$ $1.html [L]

# Redirect root to index.html
RewriteRule ^$ /index.html [L]

# Set default index file
DirectoryIndex index.html

# Enable compression
<IfModule mod_deflate.c>
    AddOutputFilterByType DEFLATE text/plain
    AddOutputFilterByType DEFLATE text/html
    AddOutputFilterByType DEFLATE text/css
    AddOutputFilterByType DEFLATE application/javascript
    AddOutputFilterByType DEFLATE application/x-javascript
</IfModule>

# Set browser caching
<IfModule mod_expires.c>
    ExpiresActive On
    ExpiresByType image/jpg "access plus 1 year"
    ExpiresByType image/jpeg "access plus 1 year"
    ExpiresByType image/gif "access plus 1 year"
    ExpiresByType image/png "access plus 1 year"
    ExpiresByType image/webp "access plus 1 year"
    ExpiresByType text/css "access plus 1 month"
    ExpiresByType application/javascript "access plus 1 month"
    ExpiresDefault "access plus 2 days"
</IfModule>"""
    
    with open(output_dir / '.htaccess', 'w') as f:
        f.write(htaccess_content)

def main():
    # Set up paths
    BASE_DIR = Path(__file__).resolve().parent
    CORE_DIR = BASE_DIR / 'core'
    TEMPLATES_DIR = CORE_DIR / 'templates'
    OUTPUT_DIR = BASE_DIR / 'static_site'
    
    # Clean output directory
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir()
    
    # Process templates
    print("Processing templates...")
    for template_path in TEMPLATES_DIR.rglob('*.html'):
        rel_path = template_path.relative_to(TEMPLATES_DIR)
        output_path = OUTPUT_DIR / rel_path
        process_template(template_path, output_path)
    
    # Copy static files
    print("\nCopying static files...")
    static_dirs = [
        CORE_DIR / 'static',
        BASE_DIR / 'assets'
    ]
    copy_static_files(static_dirs, OUTPUT_DIR)
    
    # Create .htaccess
    print("\nCreating .htaccess file...")
    create_htaccess(OUTPUT_DIR)
    
    # Create a zip file for deployment
    print("\nCreating deployment package...")
    shutil.make_archive('static_site_deploy', 'zip', OUTPUT_DIR)
    
    print(f"\nStatic site generated in {OUTPUT_DIR}")
    print("Deployment package created: static_site_deploy.zip")

if __name__ == '__main__':
    main()
