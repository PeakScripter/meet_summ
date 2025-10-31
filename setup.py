#!/usr/bin/env python3
"""
Setup script for Meeting Summarizer
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version {sys.version.split()[0]} is compatible")
    return True

def install_dependencies():
    """Install required dependencies"""
    if not os.path.exists("requirements.txt"):
        print("❌ requirements.txt not found")
        return False
    
    return run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Installing dependencies"
    )

def create_env_file():
    """Create .env file if it doesn't exist"""
    env_file = Path(".env")
    if env_file.exists():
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
        print("⚠️  Please edit .env file and add your Gemini API key")
        return True
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return False

def check_audio_system():
    """Check if audio system is available"""
    try:
        import pyaudio
        print("✅ PyAudio is available")
        return True
    except ImportError:
        print("❌ PyAudio not available - audio recording may not work")
        print("   On Windows: pip install pyaudio")
        print("   On macOS: brew install portaudio && pip install pyaudio")
        print("   On Linux: sudo apt-get install portaudio19-dev && pip install pyaudio")
        return False

def main():
    """Main setup function"""
    print("🎤 Meeting Summarizer Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Setup failed at dependency installation")
        sys.exit(1)
    
    # Create .env file
    if not create_env_file():
        print("❌ Setup failed at .env file creation")
        sys.exit(1)
    
    # Check audio system
    check_audio_system()
    
    print("\n" + "=" * 50)
    print("🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Edit .env file and add your Gemini API key")
    print("2. Get your API key from: https://makersuite.google.com/app/apikey")
    print("3. Run the application: python main.py")
    print("4. Open http://localhost:8000 in your browser")
    print("\nFor troubleshooting, see README.md")

if __name__ == "__main__":
    main()
