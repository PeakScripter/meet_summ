import wave
import threading
import time
from typing import Callable, Optional, List
import speech_recognition as sr
from pydub import AudioSegment
from pydub.silence import split_on_silence
import io
from config import Config

# Try to import pyaudio, handle if not available
try:
    import pyaudio
    PYAUDIO_AVAILABLE = True
except ImportError:
    PYAUDIO_AVAILABLE = False
    print("WARNING: PyAudio not available. Real-time audio recording disabled.")
    print("   Install PyAudio for full functionality: pip install pyaudio")

class AudioProcessor:
    def __init__(self):
        self.recording = False
        self.audio_data = []
        self.recognizer = sr.Recognizer()
        
        if PYAUDIO_AVAILABLE:
            self.audio = pyaudio.PyAudio()
            self.microphone = sr.Microphone()
            # Adjust for ambient noise
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source)
        else:
            self.audio = None
            self.microphone = None
            print("WARNING: Audio recording not available - PyAudio not installed")
    
    def start_recording(self, callback: Callable[[str], None]):
        """
        Start recording audio and transcribing in real-time
        """
        if not PYAUDIO_AVAILABLE:
            print("❌ Cannot start recording - PyAudio not available")
            return None, None
            
        self.recording = True
        self.audio_data = []
        
        def record_audio():
            stream = self.audio.open(
                format=pyaudio.paInt16,
                channels=Config.CHANNELS,
                rate=Config.SAMPLE_RATE,
                input=True,
                frames_per_buffer=Config.CHUNK_SIZE
            )
            
            while self.recording:
                data = stream.read(Config.CHUNK_SIZE)
                self.audio_data.append(data)
            
            stream.stop_stream()
            stream.close()
        
        def transcribe_audio():
            while self.recording:
                try:
                    with self.microphone as source:
                        # Listen for audio with timeout
                        audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=5)
                    
                    # Transcribe audio
                    text = self.recognizer.recognize_google(audio)
                    if text:
                        callback(text)
                        
                except sr.WaitTimeoutError:
                    continue
                except sr.UnknownValueError:
                    continue
                except Exception as e:
                    print(f"Transcription error: {e}")
                    continue
        
        # Start recording and transcription threads
        record_thread = threading.Thread(target=record_audio)
        transcribe_thread = threading.Thread(target=transcribe_audio)
        
        record_thread.start()
        transcribe_thread.start()
        
        return record_thread, transcribe_thread
    
    def stop_recording(self):
        """
        Stop recording audio
        """
        self.recording = False
    
    def save_audio(self, filename: str):
        """
        Save recorded audio to file
        """
        if not self.audio_data:
            return
        
        wf = wave.open(filename, 'wb')
        wf.setnchannels(Config.CHANNELS)
        wf.setsampwidth(self.audio.get_sample_size(pyaudio.paInt16))
        wf.setframerate(Config.SAMPLE_RATE)
        wf.writeframes(b''.join(self.audio_data))
        wf.close()
    
    def transcribe_audio_file(self, filename: str) -> str:
        """
        Transcribe an audio file
        """
        try:
            with sr.AudioFile(filename) as source:
                audio = self.recognizer.record(source)
            
            text = self.recognizer.recognize_google(audio)
            return text
        except Exception as e:
            print(f"Error transcribing file {filename}: {e}")
            return ""
    
    def split_audio_by_silence(self, audio_file: str, min_silence_len: int = 1000) -> List[AudioSegment]:
        """
        Split audio file by silence for speaker diarization
        """
        try:
            audio = AudioSegment.from_wav(audio_file)
            chunks = split_on_silence(
                audio,
                min_silence_len=min_silence_len,
                silence_thresh=audio.dBFS-14,
                keep_silence=500
            )
            return chunks
        except Exception as e:
            print(f"Error splitting audio: {e}")
            return []
    
    def cleanup(self):
        """
        Clean up audio resources
        """
        if PYAUDIO_AVAILABLE and self.audio:
            self.audio.terminate()
