
"""
Dataset Manager for Phin and Khaen Audio Analysis
Handles dataset creation, audio feature extraction, and metadata management
"""

import json
import librosa
import numpy as np
from pathlib import Path
from typing import Dict, List, Tuple, Optional
import pandas as pd
from datetime import datetime


class IsanInstrumentDataset:
    """Manager for Phin and Khaen audio dataset"""
    
    def __init__(self, base_path: str = "./dataset"):
        self.base_path = Path(base_path)
        self.instruments = ["phin", "khaen"]
        self.phin_techniques = ["fast_plucking", "legato", "vibrato", "harmonic_plucking"]
        self.khaen_techniques = ["single_note", "harmonic_overblow", "drone", "melodic_phrase"]
        self._create_directory_structure()
    
    def _create_directory_structure(self):
        """Create the standardized dataset directory structure"""
        # Create main directories
        self.base_path.mkdir(exist_ok=True)
        (self.base_path / "metadata").mkdir(exist_ok=True)
        (self.base_path / "processed_features").mkdir(exist_ok=True)
        (self.base_path / "annotations").mkdir(exist_ok=True)
        
        # Create instrument-specific directories
        for instrument in self.instruments:
            instrument_path = self.base_path / instrument
            instrument_path.mkdir(exist_ok=True)
            
            techniques = self.phin_techniques if instrument == "phin" else self.khaen_techniques
            for technique in techniques:
                technique_path = instrument_path / technique
                technique_path.mkdir(exist_ok=True)
        
        print(f"✓ Dataset structure created at {self.base_path}")
    
    def create_metadata_entry(
        self,
        instrument: str,
        technique: str,
        performer: str,
        recording_date: str,
        location: str,
        key: str,
        tempo: str,
        cultural_context: str,
        additional_info: Optional[Dict] = None
    ) -> Dict:
        """Create a standardized metadata entry"""
        metadata = {
            "instrument": instrument,
            "technique": technique,
            "performer": performer,
            "recording_date": recording_date,
            "location": location,
            "key": key,
            "tempo": tempo,
            "cultural_context": cultural_context,
            "created_at": datetime.now().isoformat(),
            "sample_rate": 44100,
            "bit_depth": 24,
            "consent_obtained": True,
            "license": "Research Use Only - Cultural Heritage"
        }
        
        if additional_info:
            metadata.update(additional_info)
        
        return metadata
    
    def save_metadata(self, metadata: Dict, file_path: Path):
        """Save metadata as JSON file"""
        metadata_path = file_path.with_suffix('.json')
        with open(metadata_path, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2, ensure_ascii=False)
        print(f"✓ Metadata saved: {metadata_path}")
    
    def extract_audio_features(self, audio_path: str) -> Dict[str, np.ndarray]:
        """
        Extract comprehensive audio features for Phin/Khaen analysis
        
        Returns:
            Dictionary containing various acoustic features
        """
        # Load audio file
        y, sr = librosa.load(audio_path, sr=44100)
        
        # Spectral features
        mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
        chroma = librosa.feature.chroma_stft(y=y, sr=sr)
        spectral_centroid = librosa.feature.spectral_centroid(y=y, sr=sr)
        spectral_rolloff = librosa.feature.spectral_rolloff(y=y, sr=sr)
        spectral_bandwidth = librosa.feature.spectral_bandwidth(y=y, sr=sr)
        
        # Temporal features
        zero_crossing_rate = librosa.feature.zero_crossing_rate(y)
        rms = librosa.feature.rms(y=y)
        
        # Onset detection (crucial for Phin plucking and Khaen breath dynamics)
        onset_env = librosa.onset.onset_strength(y=y, sr=sr)
        onset_frames = librosa.onset.onset_detect(y=y, sr=sr)
        onset_times = librosa.frames_to_time(onset_frames, sr=sr)
        
        # Pitch tracking
        pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
        
        # Harmonic and percussive separation (useful for instrument identification)
        y_harmonic, y_percussive = librosa.effects.hpss(y)
        
        features = {
            "mfcc": mfccs,
            "mfcc_mean": np.mean(mfccs, axis=1),
            "mfcc_std": np.std(mfccs, axis=1),
            "chroma": chroma,
            "chroma_mean": np.mean(chroma, axis=1),
            "spectral_centroid": spectral_centroid,
            "spectral_centroid_mean": np.mean(spectral_centroid),
            "spectral_rolloff": spectral_rolloff,
            "spectral_bandwidth": spectral_bandwidth,
            "zero_crossing_rate": zero_crossing_rate,
            "rms": rms,
            "rms_mean": np.mean(rms),
            "onset_strength": onset_env,
            "onset_times": onset_times,
            "onset_count": len(onset_times),
            "pitch_mean": np.mean(pitches[pitches > 0]) if np.any(pitches > 0) else 0,
            "duration": librosa.get_duration(y=y, sr=sr),
            "tempo": librosa.beat.tempo(y=y, sr=sr)[0],
            "harmonic_ratio": np.sum(np.abs(y_harmonic)) / (np.sum(np.abs(y)) + 1e-10)
        }
        
        return features
    
    def create_feature_vector(self, audio_path: str) -> np.ndarray:
        """
        Create a consolidated feature vector for ML training
        Combines MFCCs and Chroma features as in the template
        """
        y, sr = librosa.load(audio_path, sr=44100)
        mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
        chroma = librosa.feature.chroma_stft(y=y, sr=sr)
        
        # Combine mean features
        feature_vector = np.concatenate([
            np.mean(mfccs, axis=1),
            np.mean(chroma, axis=1)
        ])
        
        return feature_vector
    
    def save_features(self, features: Dict, output_path: Path):
        """Save extracted features to disk"""
        np.savez_compressed(
            output_path.with_suffix('.npz'),
            **{k: v for k, v in features.items() if isinstance(v, np.ndarray)}
        )
        
        # Save summary statistics as JSON
        summary = {
            k: float(v) if isinstance(v, (np.floating, float)) else int(v) if isinstance(v, (np.integer, int)) else str(v)
            for k, v in features.items()
            if not isinstance(v, np.ndarray) or v.size == 1
        }
        
        with open(output_path.with_suffix('.features.json'), 'w') as f:
            json.dump(summary, f, indent=2)
    
    def process_recording(
        self,
        audio_path: str,
        metadata: Dict,
        save_features: bool = True
    ) -> Tuple[Dict, np.ndarray]:
        """
        Complete processing pipeline for a single recording
        
        Returns:
            Tuple of (features_dict, feature_vector)
        """
        print(f"Processing: {audio_path}")
        
        # Extract features
        features = self.extract_audio_features(audio_path)
        feature_vector = self.create_feature_vector(audio_path)
        
        # Determine save location
        instrument = metadata['instrument']
        technique = metadata['technique']
        audio_filename = Path(audio_path).stem
        
        save_dir = self.base_path / instrument / technique
        
        # Save metadata
        metadata_path = save_dir / f"{audio_filename}_metadata"
        self.save_metadata(metadata, metadata_path)
        
        # Save features if requested
        if save_features:
            features_path = self.base_path / "processed_features" / f"{audio_filename}_features"
            self.save_features(features, features_path)
        
        return features, feature_vector
    
    def generate_dataset_description(self):
        """Generate comprehensive dataset documentation"""
        description = """# Isan Traditional Music Dataset
## Phin (Isan Lute) and Khaen (Isan Mouth Organ) Playing Style Recognition

### Dataset Overview
This dataset contains audio recordings and annotations for training AI models to recognize and analyze 
the playing styles of two traditional Isan instruments: Phin and Khaen.

### Ethical Compliance
- ✓ All recordings obtained with explicit informed consent
- ✓ Performers and communities credited in metadata
- ✓ Cultural origins documented and respected
- ✓ Data used for research and cultural preservation purposes only

### Dataset Structure
```
/dataset
├── /phin
│   ├── /fast_plucking      # Rapid plucking technique
│   ├── /legato             # Smooth, connected notes
│   ├── /vibrato            # Pitch modulation
│   └── /harmonic_plucking  # Harmonic overtones
├── /khaen
│   ├── /single_note        # Individual note playing
│   ├── /harmonic_overblow  # Harmonic overtone technique
│   ├── /drone              # Sustained notes
│   └── /melodic_phrase     # Melodic sequences
├── /processed_features     # Extracted acoustic features (.npz, .json)
├── /annotations            # Transcriptions and detailed annotations
└── /metadata               # Dataset-level documentation
```

### Audio Specifications
- **Sample Rate**: 44.1 kHz
- **Bit Depth**: 24-bit
- **Format**: WAV (uncompressed)
- **Recording Contexts**: Solo performances and ensemble settings

### Feature Extraction
Each audio file is processed to extract:
- **MFCCs** (13 coefficients): Timbral characteristics
- **Chroma Features**: Pitch class distribution
- **Spectral Features**: Centroid, rolloff, bandwidth
- **Temporal Features**: Zero-crossing rate, RMS energy
- **Onset Detection**: Plucking patterns (Phin) and breath dynamics (Khaen)
- **Pitch Tracking**: Melodic contour analysis
- **Tempo**: Beat tracking

### Metadata Schema
Each recording includes:
- Instrument type (phin/khaen)
- Playing technique
- Performer name and credentials
- Recording date and location
- Musical key (e.g., Isan pentatonic scale)
- Tempo marking
- Cultural context (e.g., folk song, ritual music)
- Consent and licensing information

### Data Splits
- **Training**: 70%
- **Validation**: 15%
- **Test**: 15%

### Evaluation Metrics
- Technique classification accuracy
- F1-score (especially for rare techniques)
- Cross-cultural generalization
- Expert validation feedback

### Cultural Context
This dataset represents the musical traditions of:
- Northeastern Thailand (Isan region)
- Lao PDR
- Regional variations within Isan provinces

### Citation
When using this dataset, please:
1. Credit the performers and communities
2. Acknowledge the cultural heritage
3. Use responsibly for research and education

### Version Control
- Dataset versioning managed with DVC
- Changes tracked in CHANGELOG.md
- Reproducibility ensured through comprehensive documentation

### Contact & Contributions
For questions, corrections, or to contribute recordings:
- Ensure all ethical guidelines are followed
- Provide complete metadata
- Obtain proper consent documentation

---
*Dataset created for AI research in traditional music analysis*
*Respecting cultural heritage and intellectual property rights*
"""
        
        desc_path = self.base_path / "metadata" / "dataset_description.md"
        with open(desc_path, 'w', encoding='utf-8') as f:
            f.write(description)
        
        print(f"✓ Dataset description generated: {desc_path}")
    
    def create_training_manifest(self) -> pd.DataFrame:
        """Create a manifest of all recordings for training"""
        records = []
        
        for instrument in self.instruments:
            instrument_path = self.base_path / instrument
            if not instrument_path.exists():
                continue
            
            for technique_dir in instrument_path.iterdir():
                if not technique_dir.is_dir():
                    continue
                
                for metadata_file in technique_dir.glob("*_metadata.json"):
                    with open(metadata_file, 'r') as f:
                        metadata = json.load(f)
                    
                    unique_id = metadata_file.stem.replace('_metadata', '')
                    audio_file = metadata.get('audio_source_path', str(metadata_file.with_suffix('.wav')))
                    feature_file = self.base_path / "processed_features" / f"{unique_id}_features.npz"
                    
                    records.append({
                        'audio_path': str(audio_file),
                        'feature_path': str(feature_file) if feature_file.exists() else None,
                        'instrument': metadata['instrument'],
                        'technique': metadata['technique'],
                        'performer': metadata['performer'],
                        'location': metadata['location'],
                        'cultural_context': metadata['cultural_context'],
                        'tempo': metadata['tempo'],
                        'unique_id': unique_id,
                        'ethnic_group': metadata.get('ethnic_group', 'N/A')
                    })
        
        df = pd.DataFrame(records)
        manifest_path = self.base_path / "metadata" / "training_manifest.csv"
        df.to_csv(manifest_path, index=False)
        
        print(f"✓ Training manifest created: {manifest_path}")
        print(f"  Total recordings: {len(df)}")
        print(f"  Phin recordings: {len(df[df['instrument'] == 'phin'])}")
        print(f"  Khaen recordings: {len(df[df['instrument'] == 'khaen'])}")
        
        return df


def demo_usage():
    """Demonstrate dataset creation and usage"""
    
    # Initialize dataset manager
    dataset = IsanInstrumentDataset("./dataset")
    
    # Create example metadata
    phin_metadata = dataset.create_metadata_entry(
        instrument="phin",
        technique="fast_plucking",
        performer="Master Somchai Isan",
        recording_date="2025-11-20",
        location="Sakon Nakhon",
        key="Isan pentatonic scale",
        tempo="♩=80",
        cultural_context="Lam Vang folk song",
        additional_info={"recording_quality": "studio", "microphone": "Neumann U87"}
    )
    
    khaen_metadata = dataset.create_metadata_entry(
        instrument="khaen",
        technique="harmonic_overblow",
        performer="Master Boonmee Khaen",
        recording_date="2025-10-15",
        location="Udon Thani",
        key="Traditional Lao scale",
        tempo="♩=72",
        cultural_context="Mor Lam ritual music",
        additional_info={"khaen_size": "16 pipes", "tuning": "traditional"}
    )
    
    # Generate documentation
    dataset.generate_dataset_description()
    
    print("\n✓ Dataset infrastructure created successfully!")
    print("\nNext steps:")
    print("1. Add audio recordings (.wav) to appropriate technique directories")
    print("2. Process recordings using dataset.process_recording()")
    print("3. Generate training manifest with dataset.create_training_manifest()")
    print("4. Use extracted features for model training")


if __name__ == "__main__":
    demo_usage()
