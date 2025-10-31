#!/usr/bin/env python3
"""
Simple installation script for Meeting Summarizer
Bypasses PyAudio installation issues
"""

import subprocess
import sys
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

def install_core_dependencies():
    """Install core dependencies without PyAudio"""
    print("📦 Installing core dependencies...")
    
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
        "numpy==1.24.3",
        "scipy==1.11.4",
        "scikit-learn==1.3.2"
    ]
    
    success_count = 0
    for dep in dependencies:
        if run_command(f"{sys.executable} -m pip install {dep}", f"Installing {dep}"):
            success_count += 1
    
    print(f"✅ Installed {success_count}/{len(dependencies)} core dependencies")
    return success_count > len(dependencies) // 2

def try_pyaudio_alternatives():
    """Try alternative audio libraries"""
    print("\n🎵 Trying audio library alternatives...")
    
    # Try sounddevice as alternative
    if run_command("pip install sounddevice", "Installing sounddevice"):
        print("✅ sounddevice installed as PyAudio alternative")
        return True
    
    # Try pyaudio with different methods
    methods = [
        "pip install pyaudio",
        "pip install --upgrade pip && pip install pyaudio",
        "pip install --no-cache-dir pyaudio"
    ]
    
    for method in methods:
        if run_command(method, f"Trying {method}"):
            print("✅ PyAudio installed successfully!")
            return True
    
    return False

def create_env_file():
    """Create .env file"""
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
    print("🎤 Meeting Summarizer - Simple Installation")
    print("=" * 50)
    print("This script installs core dependencies and tries audio alternatives")
    print("=" * 50)
    
    # Install core dependencies
    if not install_core_dependencies():
        print("❌ Failed to install core dependencies")
        return
    
    # Try audio alternatives
    audio_success = try_pyaudio_alternatives()
    
    # Create .env file
    create_env_file()
    
    print("\n" + "=" * 50)
    print("🎉 Installation completed!")
    print("\nNext steps:")
    print("1. Edit .env file and add your Gemini API key")
    print("2. Get your API key from: https://makersuite.google.com/app/apikey")
    print("3. Run: python main.py")
    print("4. Open http://localhost:8000 in your browser")
    
    if not audio_success:
        print("\n⚠️  Audio recording may not work without PyAudio")
        print("   The application will still work for:")
        print("   - File-based audio processing")
        print("   - Text input summarization")
        print("   - Gemini API integration")
        print("\n   To fix audio recording later:")
        print("   - Install Visual Studio Build Tools")
        print("   - Or use: conda install pyaudio")

if __name__ == "__main__":
    main()
