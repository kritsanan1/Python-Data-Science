"""
Process real audio recordings from Phuthai and Toei ethnic groups
into the Isan Traditional Music Dataset
"""

from dataset_manager import IsanInstrumentDataset
from pathlib import Path
import json

def process_real_recordings():
    """Process all real recordings into the dataset"""
    
    print("\n" + "="*70)
    print("PROCESSING REAL RECORDINGS - Phuthai & Toei Ethnic Groups")
    print("="*70)
    
    dataset = IsanInstrumentDataset("./dataset")
    
    raw_audio_dir = Path("attached_assets/extracted/raw_audio")
    
    phuthai_files = sorted((raw_audio_dir / "phuthai").glob("*.wav"))
    toei_files = sorted((raw_audio_dir / "toei").glob("*.wav"))
    
    print(f"\nFound {len(phuthai_files) + len(toei_files)} files to process")
    
    processed_count = 0
    
    for i, audio_file in enumerate(phuthai_files, 1):
        print(f"\n{'='*70}")
        print(f"Processing Phuthai recording {i}/4: {audio_file.name}")
        print('='*70)
        
        metadata = dataset.create_metadata_entry(
            instrument="khaen",
            technique="melodic_phrase",
            performer=f"Phuthai Community Performer {i}",
            recording_date="2025-11",
            location="Isan Region, Thailand (Phuthai community)",
            key="Traditional Lao pentatonic scale",
            tempo="Moderate (120-140 BPM)",
            cultural_context="Phuthai ethnic group traditional music - authentic field recording",
            additional_info={
                "ethnic_group": "Phuthai",
                "recording_type": "field_recording",
                "source": "authentic_community_recording",
                "data_quality": "real_performance"
            }
        )
        
        try:
            features, vector = dataset.process_recording(
                audio_path=str(audio_file),
                metadata=metadata,
                save_features=True
            )
            print(f"✓ Successfully processed {audio_file.name}")
            print(f"  Feature vector dimension: {len(vector)}")
            processed_count += 1
        except Exception as e:
            print(f"✗ Error processing {audio_file.name}: {e}")
    
    for i, audio_file in enumerate(toei_files, 1):
        print(f"\n{'='*70}")
        print(f"Processing Toei recording {i}/1: {audio_file.name}")
        print('='*70)
        
        metadata = dataset.create_metadata_entry(
            instrument="khaen",
            technique="melodic_phrase",
            performer=f"Toei Community Performer {i}",
            recording_date="2025-11",
            location="Isan Region, Thailand (Toei community)",
            key="Traditional Lao pentatonic scale",
            tempo="Moderate (120-140 BPM)",
            cultural_context="Toei ethnic group traditional music - authentic field recording",
            additional_info={
                "ethnic_group": "Toei",
                "recording_type": "field_recording",
                "source": "authentic_community_recording",
                "data_quality": "real_performance"
            }
        )
        
        try:
            features, vector = dataset.process_recording(
                audio_path=str(audio_file),
                metadata=metadata,
                save_features=True
            )
            print(f"✓ Successfully processed {audio_file.name}")
            print(f"  Feature vector dimension: {len(vector)}")
            processed_count += 1
        except Exception as e:
            print(f"✗ Error processing {audio_file.name}: {e}")
    
    print(f"\n{'='*70}")
    print(f"PROCESSING COMPLETE")
    print(f"{'='*70}")
    print(f"Successfully processed: {processed_count}/5 recordings")
    
    manifest = dataset.create_training_manifest()
    print(f"\n📊 Training Manifest Generated:")
    print(f"  Total recordings: {len(manifest)}")
    print(f"  Instruments: {manifest['instrument'].value_counts().to_dict()}")
    print(f"  Techniques: {manifest['technique'].value_counts().to_dict()}")
    
    manifest_path = dataset.base_path / "metadata" / "training_manifest.csv"
    manifest.to_csv(manifest_path, index=False)
    print(f"\n✓ Manifest saved to: {manifest_path}")
    
    return processed_count, manifest


if __name__ == "__main__":
    count, manifest = process_real_recordings()
    print(f"\n🎵 Dataset ready for model training with {count} real recordings!")
