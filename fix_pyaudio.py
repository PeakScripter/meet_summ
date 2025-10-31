#!/usr/bin/env python3
"""
Fix PyAudio installation issues
This script tries multiple methods to install PyAudio on Windows
"""

import subprocess
import sys
import platform
import os

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        if e.stderr:
            print(f"Error: {e.stderr}")
        return False

def get_python_version():
    """Get Python version for wheel selection"""
    version = f"cp{sys.version_info.major}{sys.version_info.minor}"
    return version

def try_wheel_installation():
    """Try installing PyAudio using pre-compiled wheels"""
    print("🎯 Trying wheel installation methods...")
    
    python_version = get_python_version()
    
    # Different wheel sources and formats
    wheel_urls = [
        f"https://download.lfd.uci.edu/pythonlibs/archived/pyaudio-0.2.11-{python_version}-{python_version}-win_amd64.whl",
        f"https://download.lfd.uci.edu/pythonlibs/archived/pyaudio-0.2.11-{python_version}-{python_version}-win32.whl",
        "https://files.pythonhosted.org/packages/ab/42/b4f04721c5c5bfc196ce156b3c768998ef8c0ae3654ed29ea5020c749a6b/PyAudio-0.2.11-cp311-cp311-win_amd64.whl"
    ]
    
    for i, url in enumerate(wheel_urls, 1):
        print(f"\nMethod {i}: Trying wheel from {url.split('/')[-1]}")
        if run_command(f"pip3.11 install {url}", f"Installing wheel {i}"):
            return True
    
    return False

def try_conda_installation():
    """Try installing PyAudio using conda"""
    print("\n🐍 Trying conda installation...")
    
    # Check if conda is available
    if not run_command("conda --version", "Checking conda availability"):
        print("Conda not found, skipping...")
        return False
    
    # Try conda install
    if run_command("conda install -c conda-forge pyaudio -y", "Installing PyAudio via conda"):
        return True
    
    return False

def try_source_installation():
    """Try installing PyAudio from source"""
    print("\n🔨 Trying source installation...")
    
    # Check for build tools
    if not run_command("where cl", "Checking for Visual Studio Build Tools"):
        print("Visual Studio Build Tools not found")
        print("Please install from: https://visualstudio.microsoft.com/visual-cpp-build-tools/")
        return False
    
    # Try pip install
    if run_command("pip3.11 install pyaudio", "Installing PyAudio from source"):
        return True
    
    return False

def try_alternative_audio_library():
    """Try installing alternative audio library"""
    print("\n🎵 Trying alternative audio library...")
    
    if run_command("pip install sounddevice", "Installing sounddevice"):
        print("✅ sounddevice installed as PyAudio alternative")
        print("Note: You may need to update the code to use sounddevice")
        return True
    
    return False

def main():
    """Main function to fix PyAudio installation"""
    print("🎤 PyAudio Installation Fix")
    print("=" * 40)
    print(f"Platform: {platform.system()} {platform.release()}")
    print(f"Python: {sys.version}")
    print("=" * 40)
    
    # Try different installation methods
    methods = [
        ("Wheel Installation", try_wheel_installation),
        ("Conda Installation", try_conda_installation),
        ("Source Installation", try_source_installation),
        ("Alternative Library", try_alternative_audio_library)
    ]
    
    for method_name, method_func in methods:
        print(f"\n{'='*20} {method_name} {'='*20}")
        if method_func():
            print(f"\n🎉 {method_name} succeeded!")
            print("PyAudio should now be available for real-time audio recording.")
            return True
    
    print("\n❌ All installation methods failed")
    print("\nManual solutions:")
    print("1. Install Visual Studio Build Tools:")
    print("   https://visualstudio.microsoft.com/visual-cpp-build-tools/")
    print("   Then run: pip install pyaudio")
    print("\n2. Use Anaconda/Miniconda:")
    print("   conda install pyaudio")
    print("\n3. The application will work without PyAudio for file processing")
    
    return False

if __name__ == "__main__":
    success = main()
    if not success:
        print("\n⚠️  PyAudio installation failed, but the application will still work")
        print("   You can use file-based audio processing and text input")
    
    input("\nPress Enter to continue...")
