# Static Site Deployment Guide

This guide will help you deploy the static version of the Think Events website to any basic web hosting service.

## How to Build the Static Site

1. **Run the build script**:
   ```
   build_static.bat
   ```
   This will:
   - Collect all static files
   - Generate HTML files from your templates
   - Create a zip file named `think_events_static_site.zip`

## How to Deploy

### Option 1: Using cPanel (Most Common)
1. Log in to your hosting control panel (cPanel)
2. Go to File Manager
3. Navigate to `public_html` (or your domain's root directory)
4. Upload the contents of the `static_site` folder
   - Or upload the zip file and extract it directly in cPanel

### Option 2: Using FTP
1. Connect to your hosting using an FTP client (like FileZilla)
2. Navigate to your web root (usually `public_html` or `htdocs`)
3. Upload the contents of the `static_site` folder

## Important Notes

1. **URLs**: All internal links will be updated to work without the `.html` extension
2. **Forms**: Contact forms won't work in the static version
3. **Dynamic Content**: Any dynamic content (like event listings) will be static in this version

## Making Updates
1. Make your changes to the original Django templates
2. Run `build_static.bat` again
3. Upload only the changed files to your hosting

## Troubleshooting

- **404 Errors**: Make sure `.htaccess` is in your web root
- **Missing Images**: Check if all files were uploaded correctly
- **Slow Loading**: The site includes optimizations, but check with your hosting provider if it's still slow
