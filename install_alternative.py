#!/usr/bin/env python3
"""
Alternative installation script for Meeting Summarizer
Handles PyAudio installation issues on different platforms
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
        return False

def install_basic_dependencies():
    """Install basic dependencies without PyAudio"""
    dependencies = [
        "google-generativeai==0.3.2",
        "speechrecognition==3.10.0", 
        "pydub==0.25.1",
        "websockets==12.0",
        "fastapi==0.104.1",
        "uvicorn==0.24.0",
        "python-multipart==0.0.6",
        "pydantic==2.5.0",
        "python-dotenv==1.0.0",
        "asyncio-mqtt==0.16.1",
        "numpy==1.24.3",
        "scipy==1.11.4",
        "scikit-learn==1.3.2"
    ]
    
    for dep in dependencies:
        if not run_command(f"{sys.executable} -m pip install {dep}", f"Installing {dep}"):
            print(f"⚠️  Failed to install {dep}, continuing...")

def install_pyaudio_windows():
    """Install PyAudio on Windows using alternative methods"""
    print("🎵 Installing PyAudio on Windows...")
    
    # Method 1: pipwin
    if run_command("pip install pipwin", "Installing pipwin"):
        if run_command("pipwin install pyaudio", "Installing PyAudio via pipwin"):
            return True
    
    # Method 2: Pre-compiled wheel
    print("Trying pre-compiled wheel...")
    wheel_url = "https://download.lfd.uci.edu/pythonlibs/archived/pyaudio-0.2.11-cp311-cp311-win_amd64.whl"
    if run_command(f"pip install {wheel_url}", "Installing PyAudio from wheel"):
        return True
    
    # Method 3: Try different Python versions
    python_version = f"cp{sys.version_info.major}{sys.version_info.minor}"
    wheel_urls = [
        f"https://download.lfd.uci.edu/pythonlibs/archived/pyaudio-0.2.11-{python_version}-{python_version}-win_amd64.whl",
        f"https://download.lfd.uci.edu/pythonlibs/archived/pyaudio-0.2.11-{python_version}-{python_version}-win32.whl"
    ]
    
    for url in wheel_urls:
        if run_command(f"pip install {url}", f"Trying wheel {url}"):
            return True
    
    return False

def install_pyaudio_linux():
    """Install PyAudio on Linux"""
    print("🎵 Installing PyAudio on Linux...")
    
    # Install system dependencies first
    system_commands = [
        "sudo apt-get update",
        "sudo apt-get install -y portaudio19-dev python3-pyaudio",
        "sudo apt-get install -y libasound2-dev"
    ]
    
    for cmd in system_commands:
        if not run_command(cmd, f"Running {cmd}"):
            print(f"⚠️  System command failed: {cmd}")
    
    # Install PyAudio
    return run_command("pip install pyaudio", "Installing PyAudio")

def install_pyaudio_macos():
    """Install PyAudio on macOS"""
    print("🎵 Installing PyAudio on macOS...")
    
    # Install PortAudio via Homebrew
    if run_command("brew install portaudio", "Installing PortAudio via Homebrew"):
        return run_command("pip install pyaudio", "Installing PyAudio")
    
    return False

def install_pyaudio():
    """Install PyAudio based on platform"""
    system = platform.system().lower()
    
    if system == "windows":
        return install_pyaudio_windows()
    elif system == "linux":
        return install_pyaudio_linux()
    elif system == "darwin":  # macOS
        return install_pyaudio_macos()
    else:
        print(f"⚠️  Unsupported platform: {system}")
        return False

def create_env_file():
    """Create .env file if it doesn't exist"""
    if os.path.exists(".env"):
        print("✅ .env file already exists")
        return True
    
    env_content = """# Meeting Summarizer Configuration
GEMINI_API_KEY=your_gemini_api_key_here
PORT=8000
DEBUG=True
"""
    
    try:
        with open(".env", "w") as f:
            f.write(env_content)
        print("✅ Created .env file")
        return True
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return False

def main():
    """Main installation function"""
    print("🎤 Meeting Summarizer - Alternative Installation")
    print("=" * 60)
    print(f"Platform: {platform.system()} {platform.release()}")
    print(f"Python: {sys.version}")
    print("=" * 60)
    
    # Install basic dependencies
    print("\n📦 Installing basic dependencies...")
    install_basic_dependencies()
    
    # Try to install PyAudio
    print("\n🎵 Attempting PyAudio installation...")
    pyaudio_success = install_pyaudio()
    
    if not pyaudio_success:
        print("\n⚠️  PyAudio installation failed!")
        print("The application will work with limited audio functionality.")
        print("You can still:")
        print("- Process audio files")
        print("- Use text input for summarization")
        print("- Test the Gemini API integration")
        print("\nTo fix PyAudio later:")
        print("Windows: Use conda or install Visual Studio Build Tools")
        print("Linux: sudo apt-get install portaudio19-dev")
        print("macOS: brew install portaudio")
    
    # Create .env file
    print("\n📝 Setting up configuration...")
    create_env_file()
    
    print("\n" + "=" * 60)
    print("🎉 Installation completed!")
    print("\nNext steps:")
    print("1. Edit .env file and add your Gemini API key")
    print("2. Get your API key from: https://makersuite.google.com/app/apikey")
    print("3. Run: python main.py")
    print("4. Open http://localhost:8000 in your browser")
    
    if not pyaudio_success:
        print("\n⚠️  Note: Real-time audio recording may not work without PyAudio")
        print("   You can still test the application with file uploads")

if __name__ == "__main__":
    main()
