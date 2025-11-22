
"""
Script to process and add recordings to the dataset
"""

from dataset_manager import IsanInstrumentDataset
from pathlib import Path

def process_sample_recording():
    """Process a sample audio recording"""
    
    # Initialize dataset
    dataset = IsanInstrumentDataset("./dataset")
    
    # Example: Process a Phin recording
    # Replace 'path/to/your/audio.wav' with actual file path
    audio_path = "path/to/your/phin_recording.wav"
    
    # Check if file exists
    if not Path(audio_path).exists():
        print(f"⚠ Audio file not found: {audio_path}")
        print("\nPlease add audio files to process.")
        print("Expected format: 44.1kHz, 24-bit WAV")
        return
    
    # Create metadata
    metadata = dataset.create_metadata_entry(
        instrument="phin",
        technique="fast_plucking",
        performer="Master Somchai Isan",
        recording_date="2025-11-22",
        location="Sakon Nakhon, Thailand",
        key="Isan pentatonic scale",
        tempo="♩=80",
        cultural_context="Lam Vang folk song",
        additional_info={
            "recording_environment": "Studio",
            "consent_form_id": "CONSENT_001"
        }
    )
    
    # Process the recording
    features, feature_vector = dataset.process_recording(
        audio_path=audio_path,
        metadata=metadata,
        save_features=True
    )
    
    print(f"\n✓ Successfully processed recording!")
    print(f"  Feature vector shape: {feature_vector.shape}")
    print(f"  Saved to: dataset/phin/fast_plucking/")
    

def batch_process_directory(audio_dir: str, instrument: str, technique: str):
    """Batch process all WAV files in a directory"""
    
    dataset = IsanInstrumentDataset("./dataset")
    audio_files = list(Path(audio_dir).glob("*.wav"))
    
    if not audio_files:
        print(f"⚠ No WAV files found in {audio_dir}")
        return
    
    print(f"Found {len(audio_files)} audio files to process\n")
    
    for i, audio_path in enumerate(audio_files, 1):
        print(f"[{i}/{len(audio_files)}] Processing: {audio_path.name}")
        
        # Create metadata (customize as needed)
        metadata = dataset.create_metadata_entry(
            instrument=instrument,
            technique=technique,
            performer=f"Performer_{i}",
            recording_date="2025-11-22",
            location="Thailand",
            key="Isan pentatonic scale",
            tempo="♩=80",
            cultural_context="Traditional music"
        )
        
        try:
            features, feature_vector = dataset.process_recording(
                audio_path=str(audio_path),
                metadata=metadata,
                save_features=True
            )
            print(f"  ✓ Success\n")
        except Exception as e:
            print(f"  ✗ Error: {e}\n")


if __name__ == "__main__":
    print("=" * 60)
    print("Audio Recording Processor")
    print("=" * 60)
    
    # Example usage:
    # process_sample_recording()
    
    # Or batch process:
    # batch_process_directory("path/to/audio/folder", "phin", "fast_plucking")
    
    print("\nUsage:")
    print("1. Add WAV files to a directory")
    print("2. Update the paths in this script")
    print("3. Run: python process_sample.py")
