"""
Dataset Viewer - Display statistics and information about the Isan Traditional Music Dataset
"""

from dataset_manager import IsanInstrumentDataset
from pathlib import Path
import pandas as pd
import json

def main():
    """Display dataset information"""
    
    print("\n" + "="*70)
    print("ISAN TRADITIONAL MUSIC DATASET - Real Data Collection")
    print("="*70)
    
    dataset = IsanInstrumentDataset("./dataset")
    
    manifest_path = dataset.base_path / "metadata" / "training_manifest.csv"
    
    if manifest_path.exists():
        manifest = pd.read_csv(manifest_path)
        
        print(f"\n📊 Dataset Statistics:")
        print(f"  Total Recordings: {len(manifest)}")
        
        print(f"\n🎵 By Instrument:")
        for instrument, count in manifest['instrument'].value_counts().items():
            print(f"  - {str(instrument).upper()}: {count} recordings")
        
        print(f"\n🎼 By Technique:")
        for technique, count in manifest['technique'].value_counts().items():
            print(f"  - {str(technique).replace('_', ' ').title()}: {count} recordings")
        
        feature_dir = dataset.base_path / "processed_features"
        feature_files = list(feature_dir.glob("*.npz"))
        print(f"\n💾 Processed Features:")
        print(f"  - {len(feature_files)} feature files (.npz)")
        
        metadata_files = []
        for instrument in ['phin', 'khaen']:
            inst_dir = dataset.base_path / instrument
            if inst_dir.exists():
                metadata_files.extend(list(inst_dir.glob('*/*_metadata.json')))
        
        print(f"  - {len(metadata_files)} metadata files (.json)")
        
        print(f"\n🌏 Real Data Sources:")
        real_data_count = 0
        ethnic_groups = set()
        for metadata_file in metadata_files:
            with open(metadata_file, 'r') as f:
                meta = json.load(f)
                if 'ethnic_group' in meta:
                    ethnic_groups.add(meta['ethnic_group'])
                    real_data_count += 1
        
        print(f"  - {real_data_count} authentic field recordings")
        if ethnic_groups:
            print(f"  - From {', '.join(sorted(ethnic_groups))} ethnic groups")
        else:
            print(f"  - Ethnic group data being processed...")
        
        print(f"\n✓ Dataset ready for model training!")
        
    else:
        print("\n⚠ No training manifest found. Run process_real_dataset.py first.")
    
    print("\n" + "="*70)
    print("Dataset location: ./dataset")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
