import os
import sys
import subprocess
import platform

def check_nodejs():
    """Check if Node.js is installed"""
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"[SUCCESS] Node.js is installed: {result.stdout.strip()}")
            return True
    except FileNotFoundError:
        pass
    return False

def install_nodejs():
    """Provide instructions for installing Node.js on Windows"""
    print("[ERROR] Node.js is not installed or not in PATH")
    print("Please install Node.js from https://nodejs.org/")
    print("After installation, restart this application.")
    return False

def check_npm_package(package_name):
    """Check if npm package is available"""
    # Check if tweet-harvest directory exists in temp_node_modules
    return os.path.exists('temp_node_modules/node_modules/tweet-harvest')

def install_tweet_harvest():
    """Install tweet-harvest locally"""
    try:
        # Create a temporary directory for tweet-harvest
        os.makedirs('temp_node_modules', exist_ok=True)
        original_dir = os.getcwd()
        os.chdir('temp_node_modules')
        
        print("[INFO] Installing tweet-harvest locally...")
        result = subprocess.run([
            'cmd', '/c', 'npm init -y'
        ], capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"[ERROR] Failed to initialize npm project: {result.stderr}")
            return False
            
        result = subprocess.run([
            'cmd', '/c', 'npm install tweet-harvest'
        ], capture_output=True, text=True)
        
        # Change back to original directory
        os.chdir(original_dir)
        
        if result.returncode == 0:
            print("[SUCCESS] tweet-harvest installed successfully")
            return True
        else:
            print(f"[ERROR] Failed to install tweet-harvest: {result.stderr}")
            return False
    except Exception as e:
        print(f"[ERROR] Error installing tweet-harvest: {e}")
        # Change back to original directory in case of exception
        os.chdir(original_dir)
        return False

def setup_dependencies():
    """Setup all required dependencies"""
    print("Setting up dependencies...")
    
    # Check if we're on Windows
    if platform.system() != "Windows":
        print("[WARN] This setup is optimized for Windows")
    
    # Check Node.js
    if not check_nodejs():
        if not install_nodejs():
            return False
    
    # Check/install tweet-harvest
    if not check_npm_package('tweet-harvest'):
        if not install_tweet_harvest():
            return False
        else:
            print("[SUCCESS] tweet-harvest is available")
    
    # Install Python packages
    print("[INFO] Installing Python dependencies...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        print("[SUCCESS] Python dependencies installed")
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Failed to install Python dependencies: {e}")
        return False
    
    print("[SUCCESS] All dependencies are set up!")
    return True

if __name__ == "__main__":
    setup_dependencies()