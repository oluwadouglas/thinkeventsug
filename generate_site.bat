@echo off
echo Setting up Python environment...
pip install django

echo.
echo Generating static site...
python static_site_gen.py

echo.
echo ========================================
echo Static site generation complete!
echo ========================================
echo.
echo Files are ready in the 'static_site' directory
echo Deployment package created: static_site_deploy.zip
echo.
pause
