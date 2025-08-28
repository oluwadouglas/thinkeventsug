@echo off
echo Setting up Python environment...
python -m pip install django

echo.
echo Building static site...
python build_static_site.py

echo.
echo Creating deployment package...
powershell -command "Compress-Archive -Path 'static_site\*' -DestinationPath 'static_site_deploy.zip' -Force"

echo.
echo ========================================
echo Build complete!
echo ========================================
echo.
echo Files are ready in the 'static_site' directory
echo Deployment package created: static_site_deploy.zip
echo.
echo To deploy:
echo 1. Upload the contents of 'static_site' to your web hosting
echo 2. Or upload the zip file and extract it on your server
echo 3. Make sure .htaccess is in the root directory
echo.
pause
