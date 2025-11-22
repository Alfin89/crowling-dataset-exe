# Build script for packaging the Twitter Crawler application

import subprocess
import sys
import os

def install_pyinstaller():
    """Install PyInstaller if not already installed"""
    try:
        import PyInstaller
        print("✓ PyInstaller is already installed")
    except ImportError:
        print("📦 Installing PyInstaller...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyinstaller'])
        print("✓ PyInstaller installed")

def build_executable():
    """Build the executable using PyInstaller"""
    print("🔨 Building executable...")
    
    # PyInstaller command
    cmd = [
        'pyinstaller',
        '--name=TwitterCrawler',
        '--windowed',
        '--onedir',
        '--add-data=tweets-data;tweets-data',
        '--hidden-import=pandas',
        '--hidden-import=tabulate',
        'twitter_crawler_app.py'
    ]
    
    try:
        subprocess.run(cmd, check=True)
        print("✓ Executable built successfully!")
        print("📁 Find your application in the 'dist' folder")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error building executable: {e}")
        return False
    
    return True

def create_installer():
    """Create a Windows installer using NSIS or Inno Setup (if available)"""
    print("📦 Creating installer...")
    
    # Create installer script for Inno Setup (simpler approach)
    installer_script = """; Twitter Crawler Installer Script
[Setup]
AppName=Twitter/X Data Crawler
AppVersion=1.0
DefaultDirName={pf}\\TwitterCrawler
DefaultGroupName=Twitter Crawler
OutputDir=.
OutputBaseFilename=TwitterCrawler_Installer
Compression=lzma
SolidCompression=yes

[Files]
Source: "dist\\TwitterCrawler\\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs

[Icons]
Name: "{group}\\Twitter Crawler"; Filename: "{app}\\TwitterCrawler.exe"
Name: "{group}\\Uninstall"; Filename: "{uninstallexe}"

[Run]
Filename: "{app}\\TwitterCrawler.exe"; Description: "Launch Twitter Crawler"; Flags: nowait postinstall skipifsilent
"""
    
    with open('twitter_crawler_installer.iss', 'w', encoding='utf-8') as f:
        f.write(installer_script)
    
    print("✓ Inno Setup script created: twitter_crawler_installer.iss")
    print("💡 To create the installer, install Inno Setup and compile the .iss file")
    print("   Download from: https://jrsoftware.org/isinfo.php")

if __name__ == "__main__":
    print("🔧 Building Twitter Crawler Windows Application...")
    
    install_pyinstaller()
    
    if build_executable():
        create_installer()
        print("\n🎉 Build process completed!")
        print("📁 Your executable is in the 'dist/TwitterCrawler' folder")
        print("📝 Use 'twitter_crawler_installer.iss' to create a Windows installer")
    else:
        print("\n❌ Build process failed!")