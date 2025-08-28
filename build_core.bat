@echo off
echo Building static site from core templates...
echo.

REM Run the Python script to generate static files
python build_core_static.py

echo.
echo Creating deployment package...

REM Create a zip file of the static site
powershell -command "Compress-Archive -Path 'static_site\*' -DestinationPath 'think_events_core_static.zip' -Force"

echo.
echo =======================================
echo Build complete!
echo =======================================
echo.
echo Files are ready in the 'static_site' directory
echo Deployment package created: think_events_core_static.zip
echo.
echo To deploy:
echo 1. Upload the contents of 'static_site' to your web hosting
echo 2. Or upload the zip file and extract it on your server
echo 3. Make sure .htaccess is in the root directory
echo.
pause
