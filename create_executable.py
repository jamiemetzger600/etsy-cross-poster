#!/usr/bin/env python3
"""
Script to create a standalone executable of the Etsy Cross-Poster app
using PyInstaller. This creates a single file that can run without 
Python installation.
"""

import subprocess
import sys
import os

def install_pyinstaller():
    """Install PyInstaller if not already installed"""
    try:
        import PyInstaller
        print("✅ PyInstaller already installed")
        return True
    except ImportError:
        print("📦 Installing PyInstaller...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
            print("✅ PyInstaller installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("❌ Failed to install PyInstaller")
            return False

def create_executable():
    """Create standalone executable"""
    if not install_pyinstaller():
        return False
    
    print("🔨 Creating standalone executable...")
    
    # PyInstaller command
    cmd = [
        "pyinstaller",
        "--onefile",                    # Create single executable file
        "--windowed",                   # Hide console window (GUI app)
        "--name=EtsyCrossPoster",       # Name of executable
        "--add-data=config_template.env:.", # Include config template
        "--hidden-import=PIL._tkinter_finder", # Include tkinter support
        "--hidden-import=requests",
        "--hidden-import=beautifulsoup4",
        "--hidden-import=facebook",
        "--clean",                      # Clean build cache
        "etsy_cross_poster.py"
    ]
    
    try:
        subprocess.check_call(cmd)
        print("🎉 Executable created successfully!")
        print("📁 Find your executable in the 'dist' folder")
        print("📋 The executable is self-contained and doesn't need Python")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to create executable: {e}")
        return False

def main():
    print("🎯 Etsy Cross-Poster Executable Builder")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists("etsy_cross_poster.py"):
        print("❌ Error: etsy_cross_poster.py not found")
        print("Please run this script from the app directory")
        return
    
    # Create executable
    if create_executable():
        print("\n✅ Build completed!")
        print("\nYou can now share the executable from the 'dist' folder.")
        print("Recipients won't need Python installed to run it.")
    else:
        print("\n❌ Build failed!")

if __name__ == "__main__":
    main()