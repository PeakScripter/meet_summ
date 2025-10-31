import numpy as np
from scipy.spatial.distance import cosine
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from typing import List, Dict, Tuple
import librosa
import tempfile
import os

class SpeakerDiarization:
    def __init__(self, n_speakers: int = 2):
        self.n_speakers = n_speakers
        self.scaler = StandardScaler()
        
    def extract_features(self, audio_segment) -> np.ndarray:
        """
        Extract audio features for speaker identification
        """
        try:
            # Convert to numpy array
            if hasattr(audio_segment, 'get_array_of_samples'):
                audio_data = np.array(audio_segment.get_array_of_samples(), dtype=np.float32)
            else:
                audio_data = audio_data
            
            # Normalize
            audio_data = audio_data / np.max(np.abs(audio_data))
            
            # Extract MFCC features
            mfccs = librosa.feature.mfcc(y=audio_data, sr=16000, n_mfcc=13)
            
            # Extract spectral features
            spectral_centroids = librosa.feature.spectral_centroid(y=audio_data, sr=16000)
            spectral_rolloff = librosa.feature.spectral_rolloff(y=audio_data, sr=16000)
            zero_crossing_rate = librosa.feature.zero_crossing_rate(audio_data)
            
            # Combine features
            features = np.concatenate([
                np.mean(mfccs, axis=1),
                np.std(mfccs, axis=1),
                np.mean(spectral_centroids),
                np.mean(spectral_rolloff),
                np.mean(zero_crossing_rate)
            ])
            
            return features
        except Exception as e:
            print(f"Error extracting features: {e}")
            return np.zeros(20)  # Return zero vector if feature extraction fails
    
    def cluster_speakers(self, audio_chunks: List) -> List[int]:
        """
        Cluster audio chunks by speaker
        """
        if len(audio_chunks) < 2:
            return [0] * len(audio_chunks)
        
        # Extract features for each chunk
        features = []
        for chunk in audio_chunks:
            feature_vector = self.extract_features(chunk)
            features.append(feature_vector)
        
        features = np.array(features)
        
        # Normalize features
        features_scaled = self.scaler.fit_transform(features)
        
        # Cluster using K-means
        kmeans = KMeans(n_clusters=min(self.n_speakers, len(audio_chunks)), random_state=42)
        speaker_labels = kmeans.fit_predict(features_scaled)
        
        return speaker_labels.tolist()
    
    def diarize_meeting(self, audio_file: str) -> List[Dict]:
        """
        Perform speaker diarization on meeting audio
        """
        from audio_processor import AudioProcessor
        
        audio_processor = AudioProcessor()
        audio_chunks = audio_processor.split_audio_by_silence(audio_file)
        
        if not audio_chunks:
            return []
        
        # Cluster speakers
        speaker_labels = self.cluster_speakers(audio_chunks)
        
        # Create diarization results
        results = []
        current_speaker = None
        current_start = 0
        
        for i, (chunk, speaker_id) in enumerate(zip(audio_chunks, speaker_labels)):
            if current_speaker != speaker_id:
                if current_speaker is not None:
                    # End previous speaker segment
                    results.append({
                        'speaker': f'Speaker_{current_speaker}',
                        'start_time': current_start,
                        'end_time': current_start + len(chunk) / 1000,  # Convert to seconds
                        'duration': len(chunk) / 1000
                    })
                
                # Start new speaker segment
                current_speaker = speaker_id
                current_start = sum(len(c) for c in audio_chunks[:i]) / 1000
            
            current_start += len(chunk) / 1000
        
        # Add final segment
        if current_speaker is not None:
            results.append({
                'speaker': f'Speaker_{current_speaker}',
                'start_time': current_start,
                'end_time': current_start + len(audio_chunks[-1]) / 1000,
                'duration': len(audio_chunks[-1]) / 1000
            })
        
        return results
    
    def get_speaker_statistics(self, diarization_results: List[Dict]) -> Dict:
        """
        Get statistics about speaker participation
        """
        speaker_stats = {}
        
        for segment in diarization_results:
            speaker = segment['speaker']
            duration = segment['duration']
            
            if speaker not in speaker_stats:
                speaker_stats[speaker] = {
                    'total_time': 0,
                    'segments': 0,
                    'average_segment_length': 0
                }
            
            speaker_stats[speaker]['total_time'] += duration
            speaker_stats[speaker]['segments'] += 1
        
        # Calculate average segment length
        for speaker in speaker_stats:
            stats = speaker_stats[speaker]
            stats['average_segment_length'] = stats['total_time'] / stats['segments']
        
        return speaker_stats
