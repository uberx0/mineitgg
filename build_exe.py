import os
import subprocess
import sys

def build():
    print("Starting build process for MineItGG...")
    
    # Verify PyInstaller is installed
    try:
        import PyInstaller
    except ImportError:
        print("Error: PyInstaller is not installed. Installing it via pip...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])

    cmd = [
        "pyinstaller",
        "--onefile",
        "--noconsole",
        "--name=MineItGG",
        "--icon=icon.ico",
        "--add-data=playit.exe;.",
        "--add-data=java;java",
        "--add-data=templates;templates",
        "mineitgg.py"
    ]
    
    print(f"Running command: {' '.join(cmd)}")
    subprocess.check_call(cmd)
    print("Build complete! The executable is located in the 'dist' directory.")

if __name__ == "__main__":
    build()
