@echo off
echo Building static site...
echo.

REM Create output directory
if exist static_site (
    echo Removing old static site...
    rmdir /s /q static_site
)

echo Collecting static files...
python manage.py collectstatic --noinput

echo Generating static HTML...
python generate_static.py

echo Creating deployment package...
powershell -command "Compress-Archive -Path 'static_site\*' -DestinationPath 'think_events_static_site.zip' -Force"

echo.
echo =======================================
echo Static site build complete!
echo =======================================
echo.
echo Files are ready in the 'static_site' directory
echo Deployment package created: think_events_static_site.zip
echo.
echo To deploy:
echo 1. Upload the contents of 'static_site' to your web hosting
echo 2. Or upload the zip file and extract it on your server
echo 3. Make sure .htaccess is in the root directory
echo.
pause
