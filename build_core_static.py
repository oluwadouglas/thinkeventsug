import os
import shutil
from pathlib import Path

def copy_and_fix_paths(src_dir, dest_dir, static_url='static'):
    """Copy files and update static paths in HTML files."""
    src_dir = Path(src_dir)
    dest_dir = Path(dest_dir)
    
    # Create destination directory if it doesn't exist
    dest_dir.mkdir(parents=True, exist_ok=True)
    
    # Copy all files and directories
    for item in src_dir.glob('**/*'):
        if item.is_file() and item.suffix.lower() in ['.html', '.css', '.js']:
            # Calculate relative path for destination
            rel_path = item.relative_to(src_dir)
            dest_path = dest_dir / rel_path
            
            # Create parent directories if they don't exist
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Read the file content
            with open(item, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Update static paths
            content = content.replace('href="../', f'href="/{static_url}/')
            content = content.replace('src="../', f'src="/{static_url}/')
            content = content.replace('url(../', f'url(/{static_url}/')
            content = content.replace('url("../', f'url("/{static_url}/')
            content = content.replace('url(\'../', f'url(\'/{static_url}/')
            
            # Write the updated content
            with open(dest_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            print(f"Processed: {rel_path}")

# Set up directories
base_dir = Path('.').resolve()
core_dir = base_dir / 'core'
templates_dir = core_dir / 'templates'
static_dir = core_dir / 'static'
output_dir = base_dir / 'static_site'

# Clean output directory
if output_dir.exists():
    shutil.rmtree(output_dir)
output_dir.mkdir()

print("Copying template files...")
copy_and_fix_paths(templates_dir, output_dir)

print("\nCopying static files...")
shutil.copytree(static_dir, output_dir / 'static')

print("\nCreating .htaccess file...")
with open(output_dir / '.htaccess', 'w', encoding='utf-8') as f:
    f.write("""# Enable URL rewriting
RewriteEngine On

# Remove .html extension
RewriteCond %{REQUEST_FILENAME} !-d
RewriteCond %{REQUEST_FILENAME}.html -f
RewriteRule ^(.*)$ $1.html [L]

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
</IfModule>""")

print("\nStatic site generated in 'static_site' directory.")
print("You can now upload the contents of 'static_site' to your web hosting.")
