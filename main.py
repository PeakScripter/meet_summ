#!/usr/bin/env python3
"""
Meeting Summarizer - Real-time meeting transcription and AI-powered summarization
Using Gemini API for intelligent text processing and summarization
"""

import asyncio
import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
from api_server import app
from config import Config

# Mount static files for web interface
app.mount("/static", StaticFiles(directory="."), name="static")

@app.get("/")
async def serve_web_interface():
    """
    Serve the web interface
    """
    return FileResponse("web_interface.html")

def main():
    """
    Main entry point for the application
    """
    print("Meeting Summarizer")
    print("=" * 50)
    print(f"Starting server on port {Config.PORT}")
    print(f"Debug mode: {Config.DEBUG}")
    print("=" * 50)
    print("Web interface: http://localhost:8000")
    print("API docs: http://localhost:8000/docs")
    print("=" * 50)
    
    # Check for required environment variables
    if not Config.GEMINI_API_KEY:
        print("WARNING: GEMINI_API_KEY not found in environment variables")
        print("   Please set your Gemini API key in a .env file or environment variable")
        print("   Get your API key from: https://makersuite.google.com/app/apikey")
        print()
    
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=Config.PORT, 
        # debug=Config.DEBUG,
        log_level="info"
    )

if __name__ == "__main__":
    main()
