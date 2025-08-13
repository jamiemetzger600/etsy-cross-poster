#!/usr/bin/env python3
"""
Script to create a distribution package of the Etsy Cross-Poster app
"""

import os
import shutil
import zipfile
from datetime import datetime

def create_distribution_package():
    """Create a complete distribution package"""
    
    print("📦 Creating Etsy Cross-Poster Distribution Package...")
    
    # Create package directory
    package_name = f"EtsyCrossPoster_v1.0_{datetime.now().strftime('%Y%m%d')}"
    package_dir = f"dist/{package_name}"
    
    # Clean and create dist directory
    if os.path.exists("dist"):
        shutil.rmtree("dist")
    os.makedirs(package_dir)
    
    # Files to include in distribution
    files_to_copy = [
        "etsy_cross_poster.py",
        "etsy_scraper.py",
        "requirements.txt",
        "config_template.env",
        "run_app.sh",
        "run_app.bat",
        "install.sh",
        "install.bat",
        "README.md",
        "INSTALLATION_GUIDE.md"
    ]
    
    # Copy files
    print("📁 Copying files...")
    for file in files_to_copy:
        if os.path.exists(file):
            shutil.copy2(file, package_dir)
            print(f"   ✅ {file}")
        else:
            print(f"   ⚠️  {file} not found, skipping")
    
    # Create ZIP file
    zip_name = f"dist/{package_name}.zip"
    print(f"🗜️  Creating ZIP file: {zip_name}")
    
    with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(package_dir):
            for file in files:
                file_path = os.path.join(root, file)
                # Get relative path for ZIP
                arcname = os.path.relpath(file_path, "dist")
                zipf.write(file_path, arcname)
    
    # Create simple instructions file
    instructions_file = f"dist/QUICK_START_{package_name}.txt"
    with open(instructions_file, 'w') as f:
        f.write(f"""🎯 ETSY CROSS-POSTER - QUICK START
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}

📋 WHAT YOU RECEIVED:
{package_name}.zip - Complete application package

🚀 TO INSTALL & RUN:

FOR MACOS/LINUX:
1. Extract the ZIP file
2. Open Terminal in the extracted folder
3. Run: ./install.sh
4. Run: ./run_app.sh

FOR WINDOWS:
1. Extract the ZIP file
2. Double-click install.bat
3. Double-click run_app.bat

📖 NEED HELP?
Read INSTALLATION_GUIDE.md for detailed instructions

⚙️ CONFIGURATION:
- Open the app
- Go to Settings tab
- Add your social media API keys
- Start posting!

🎉 ENJOY YOUR ETSY CROSS-POSTER!
""")
    
    # Clean up temporary directory
    shutil.rmtree(package_dir)
    
    print(f"\n🎉 Distribution package created successfully!")
    print(f"📁 Package location: {zip_name}")
    print(f"📋 Instructions: {instructions_file}")
    print(f"📏 Package size: {os.path.getsize(zip_name) / 1024 / 1024:.1f} MB")
    
    return zip_name

def main():
    print("🎯 Etsy Cross-Poster Distribution Packager")
    print("=" * 50)
    
    try:
        zip_file = create_distribution_package()
        print(f"\n✅ Ready to share: {zip_file}")
        print("\nYour app is now packaged and ready to share!")
        print("Recipients just need to extract and run the install script.")
        
    except Exception as e:
        print(f"\n❌ Error creating package: {e}")

if __name__ == "__main__":
    main()