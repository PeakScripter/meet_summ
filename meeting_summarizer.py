import asyncio
import time
from typing import List, Dict, Any, Optional
from datetime import datetime
import json
from gemini_client import GeminiClient
from audio_processor import AudioProcessor
from speaker_diarization import SpeakerDiarization

class MeetingSummarizer:
    def __init__(self):
        self.gemini_client = GeminiClient()
        self.audio_processor = AudioProcessor()
        self.speaker_diarization = SpeakerDiarization()
        
        self.meeting_data = {
            'transcript': '',
            'speakers': [],
            'summary': '',
            'action_items': [],
            'decisions': [],
            'start_time': None,
            'end_time': None,
            'real_time_updates': []
        }
        
        self.is_recording = False
        self.last_summary_time = 0
        self.summary_interval = 300  # 5 minutes
    
    async def start_meeting(self, meeting_id: str = None):
        """
        Start a new meeting session
        """
        self.meeting_data = {
            'meeting_id': meeting_id or f"meeting_{int(time.time())}",
            'transcript': '',
            'speakers': [],
            'summary': '',
            'action_items': [],
            'decisions': [],
            'start_time': datetime.now().isoformat(),
            'end_time': None,
            'real_time_updates': []
        }
        
        self.is_recording = True
        self.last_summary_time = time.time()
        
        # Start audio recording
        def transcript_callback(text: str):
            asyncio.create_task(self._process_new_transcript(text))
        
        record_thread, transcribe_thread = self.audio_processor.start_recording(transcript_callback)
        
        return {
            'meeting_id': self.meeting_data['meeting_id'],
            'status': 'started',
            'start_time': self.meeting_data['start_time']
        }
    
    async def _process_new_transcript(self, text: str):
        """
        Process new transcript text
        """
        if not text.strip():
            return
        
        # Add to transcript
        timestamp = datetime.now().isoformat()
        self.meeting_data['transcript'] += f"[{timestamp}] {text}\n"
        
        # Check if it's time for a real-time summary update
        current_time = time.time()
        if current_time - self.last_summary_time >= self.summary_interval:
            await self._generate_real_time_summary()
            self.last_summary_time = current_time
    
    async def _generate_real_time_summary(self):
        """
        Generate real-time summary update
        """
        if not self.meeting_data['transcript']:
            return
        
        try:
            # Get recent transcript (last 5 minutes)
            recent_transcript = self.meeting_data['transcript'][-2000:]  # Last 2000 characters
            
            # Generate summary update
            summary_update = await self.gemini_client.real_time_summary(
                recent_transcript, 
                self.meeting_data['summary']
            )
            
            # Extract new action items
            action_items = await self.gemini_client.extract_action_items(recent_transcript)
            
            # Update meeting data
            self.meeting_data['summary'] = summary_update
            self.meeting_data['action_items'].extend(action_items)
            
            # Add to real-time updates
            self.meeting_data['real_time_updates'].append({
                'timestamp': datetime.now().isoformat(),
                'summary': summary_update,
                'new_action_items': action_items
            })
            
        except Exception as e:
            print(f"Error generating real-time summary: {e}")
    
    async def stop_meeting(self):
        """
        Stop the meeting and generate final summary
        """
        self.is_recording = False
        self.audio_processor.stop_recording()
        
        self.meeting_data['end_time'] = datetime.now().isoformat()
        
        # Generate final comprehensive summary
        if self.meeting_data['transcript']:
            final_summary = await self.gemini_client.summarize_meeting_transcript(
                self.meeting_data['transcript']
            )
            
            self.meeting_data.update(final_summary)
        
        return self.meeting_data
    
    async def get_meeting_status(self):
        """
        Get current meeting status and data
        """
        return {
            'meeting_id': self.meeting_data['meeting_id'],
            'is_recording': self.is_recording,
            'duration': self._get_meeting_duration(),
            'transcript_length': len(self.meeting_data['transcript']),
            'action_items_count': len(self.meeting_data['action_items']),
            'last_update': self.meeting_data['real_time_updates'][-1] if self.meeting_data['real_time_updates'] else None
        }
    
    def _get_meeting_duration(self) -> int:
        """
        Get meeting duration in seconds
        """
        if not self.meeting_data['start_time']:
            return 0
        
        start_time = datetime.fromisoformat(self.meeting_data['start_time'])
        end_time = datetime.now() if self.is_recording else datetime.fromisoformat(self.meeting_data['end_time'])
        
        return int((end_time - start_time).total_seconds())
    
    async def export_meeting_data(self, format: str = 'json') -> str:
        """
        Export meeting data in specified format
        """
        if format == 'json':
            return json.dumps(self.meeting_data, indent=2)
        elif format == 'text':
            return self._format_text_export()
        else:
            raise ValueError(f"Unsupported format: {format}")
    
    def _format_text_export(self) -> str:
        """
        Format meeting data as readable text
        """
        output = []
        output.append(f"Meeting ID: {self.meeting_data['meeting_id']}")
        output.append(f"Start Time: {self.meeting_data['start_time']}")
        output.append(f"End Time: {self.meeting_data['end_time']}")
        output.append(f"Duration: {self._get_meeting_duration()} seconds")
        output.append("\n" + "="*50)
        output.append("SUMMARY")
        output.append("="*50)
        output.append(self.meeting_data['summary'])
        
        if self.meeting_data['action_items']:
            output.append("\n" + "="*50)
            output.append("ACTION ITEMS")
            output.append("="*50)
            for i, item in enumerate(self.meeting_data['action_items'], 1):
                output.append(f"{i}. {item.get('task', 'N/A')}")
                if item.get('owner'):
                    output.append(f"   Owner: {item['owner']}")
                if item.get('due_date'):
                    output.append(f"   Due: {item['due_date']}")
                output.append("")
        
        if self.meeting_data['decisions']:
            output.append("\n" + "="*50)
            output.append("DECISIONS")
            output.append("="*50)
            for i, decision in enumerate(self.meeting_data['decisions'], 1):
                output.append(f"{i}. {decision}")
        
        return "\n".join(output)
