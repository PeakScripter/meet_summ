# Meeting Summarizer

A real-time meeting transcription and AI-powered summarization tool using Google's Gemini API. This application provides speaker diarization, automatic action item extraction, and intelligent meeting summaries.

## Features

- 🎤 **Real-time Audio Transcription**: Live speech-to-text conversion
- 🤖 **AI-Powered Summarization**: Using Google Gemini API for intelligent text processing
- 👥 **Speaker Diarization**: Automatic speaker identification and separation
- ✅ **Action Item Extraction**: Automatic detection and extraction of tasks and decisions
- 📊 **Real-time Updates**: Live meeting status and progress tracking
- 🌐 **Web Interface**: Modern, responsive web UI for easy interaction
- 📤 **Export Options**: Export meeting data as JSON or formatted text

## Prerequisites

- Python 3.8 or higher
- Google Gemini API key
- Microphone access for audio recording

## Installation

### Quick Start (Recommended)

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd meet_summ
   ```

2. **Run the installation script**:
   ```bash
   # For Windows
   install_windows.bat
   
   # For Linux/macOS
   python install_alternative.py
   ```

### Manual Installation

1. **Install basic dependencies**:
   ```bash
   pip install google-generativeai==0.3.2
   pip install speechrecognition==3.10.0
   pip install pydub==0.25.1
   pip install websockets==12.0
   pip install fastapi==0.104.1
   pip install uvicorn==0.24.0
   pip install python-multipart==0.0.6
   pip install pydantic==2.5.0
   pip install python-dotenv==1.0.0
   pip install numpy==1.24.3
   pip install scipy==1.11.4
   pip install scikit-learn==1.3.2
   ```

2. **Install PyAudio (Audio Recording)**:
   
   **Windows:**
   ```bash
   # Method 1: Using pipwin (recommended)
   pip install pipwin
   pipwin install pyaudio
   
   # Method 2: Pre-compiled wheel
   pip install https://download.lfd.uci.edu/pythonlibs/archived/pyaudio-0.2.11-cp311-cp311-win_amd64.whl
   
   # Method 3: Using conda
   conda install pyaudio
   ```
   
   **Linux:**
   ```bash
   sudo apt-get install portaudio19-dev
   pip install pyaudio
   ```
   
   **macOS:**
   ```bash
   brew install portaudio
   pip install pyaudio
   ```

3. **Set up environment variables**:
   Create a `.env` file in the project root:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   PORT=8000
   DEBUG=True
   ```

4. **Get your Gemini API key**:
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key
   - Add it to your `.env` file

## Usage

### Starting the Application

```bash
python main.py
```

The application will start on `http://localhost:8000` by default.

### Web Interface

1. Open your browser and navigate to `http://localhost:8000`
2. Click "Start Meeting" to begin recording
3. Speak into your microphone - the app will transcribe in real-time
4. View live summaries, action items, and decisions
5. Click "Stop Meeting" to end the session
6. Export your meeting data in JSON or text format

### API Endpoints

- `GET /` - Web interface
- `POST /meeting/start` - Start a new meeting
- `POST /meeting/stop` - Stop current meeting
- `GET /meeting/status` - Get meeting status
- `GET /meeting/data` - Get meeting data
- `POST /meeting/export` - Export meeting data
- `WebSocket /ws` - Real-time updates

## Configuration

Edit `config.py` to customize:

- Audio settings (sample rate, chunk size)
- Meeting duration limits
- Summarization intervals
- Speaker diarization parameters

## Architecture

### Core Components

- **`gemini_client.py`**: Gemini API integration for text processing
- **`audio_processor.py`**: Audio recording and transcription
- **`speaker_diarization.py`**: Speaker identification and separation
- **`meeting_summarizer.py`**: Main orchestrator for meeting processing
- **`api_server.py`**: FastAPI server with REST and WebSocket endpoints
- **`web_interface.html`**: Modern web UI for user interaction

### Data Flow

1. **Audio Input** → Microphone captures audio
2. **Transcription** → Speech-to-text conversion
3. **Speaker Diarization** → Identify different speakers
4. **AI Processing** → Gemini API analyzes text
5. **Real-time Updates** → Live summaries and action items
6. **Export** → Generate final meeting report

## Features in Detail

### Real-time Transcription
- Continuous audio recording
- Live speech-to-text conversion
- Automatic silence detection
- Real-time transcript updates

### AI-Powered Analysis
- Intelligent meeting summarization
- Automatic action item extraction
- Decision identification
- Topic analysis
- Next steps generation

### Speaker Diarization
- Automatic speaker identification
- Speaker participation statistics
- Time-based speaker segments
- Multi-speaker meeting support

### Export Options
- **JSON Format**: Structured data for integration
- **Text Format**: Human-readable meeting report
- **Real-time Updates**: Live meeting progress

## Troubleshooting

### PyAudio Installation Issues

**Windows PyAudio Error:**
```
error: Microsoft Visual C++ 14.0 is required
```

**Solutions:**
1. **Use pipwin (Recommended):**
   ```bash
   pip install pipwin
   pipwin install pyaudio
   ```

2. **Use pre-compiled wheel:**
   ```bash
   pip install https://download.lfd.uci.edu/pythonlibs/archived/pyaudio-0.2.11-cp311-cp311-win_amd64.whl
   ```

3. **Use conda:**
   ```bash
   conda install pyaudio
   ```

4. **Install Visual Studio Build Tools:**
   - Download from Microsoft
   - Install C++ build tools
   - Run: `pip install pyaudio`

**Linux PyAudio Error:**
```
fatal error: portaudio.h: No such file or directory
```

**Solution:**
```bash
sudo apt-get install portaudio19-dev
pip install pyaudio
```

**macOS PyAudio Error:**
```
fatal error: 'portaudio.h' file not found
```

**Solution:**
```bash
brew install portaudio
pip install pyaudio
```

### Application Works Without PyAudio

If PyAudio installation fails, the application will still work with limited functionality:
- ✅ File-based audio processing
- ✅ Text input for summarization  
- ✅ Gemini API integration
- ✅ Web interface
- ❌ Real-time microphone recording

### Common Issues

1. **Microphone not working**:
   - Check microphone permissions
   - Ensure microphone is not being used by other applications
   - Try different audio input devices

2. **Transcription not working**:
   - Check internet connection (uses Google Speech API)
   - Ensure clear audio input
   - Check microphone levels

3. **Gemini API errors**:
   - Verify API key is correct
   - Check API quota limits
   - Ensure stable internet connection

### Audio Requirements

- Clear audio input
- Minimal background noise
- Stable internet connection
- Compatible audio drivers

## Development

### Adding New Features

1. **Custom AI Prompts**: Modify prompts in `gemini_client.py`
2. **Audio Processing**: Extend `audio_processor.py`
3. **UI Customization**: Update `web_interface.html`
4. **API Extensions**: Add endpoints in `api_server.py`

### Testing

```bash
# Run the application
python main.py

# Test API endpoints
curl -X POST http://localhost:8000/meeting/start
curl -X GET http://localhost:8000/meeting/status
```

## License

This project is open source and available under the MIT License.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Support

For issues and questions:
- Check the troubleshooting section
- Review the API documentation at `/docs`
- Open an issue on GitHub

---

**Note**: This application requires a stable internet connection for AI processing and transcription services.
