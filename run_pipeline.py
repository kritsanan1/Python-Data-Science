
"""
Complete end-to-end pipeline for dataset creation and model training
"""

import sys
from pathlib import Path

def run_complete_pipeline():
    """Execute the full pipeline"""
    
    print("=" * 70)
    print("ISAN MUSIC AI - COMPLETE PIPELINE")
    print("=" * 70)
    
    # Step 1: Generate test data (optional)
    print("\n[1/4] Generating synthetic test data...")
    try:
        from generate_test_data import generate_test_dataset
        generate_test_dataset()
    except Exception as e:
        print(f"⚠ Skipping test data generation: {e}")
    
    # Step 2: Process recordings
    print("\n[2/4] Processing recordings...")
    try:
        from process_sample import batch_process_directory
        from dataset_manager import IsanInstrumentDataset
        
        # Process test audio if it exists
        test_audio = Path("./test_audio")
        if test_audio.exists():
            dataset = IsanInstrumentDataset("./dataset")
            
            # Process Phin files
            for technique in dataset.phin_techniques:
                files = list(test_audio.glob(f"phin_{technique}_*.wav"))
                if files:
                    batch_process_directory(test_audio, "phin", technique)
            
            # Process Khaen files
            for technique in dataset.khaen_techniques:
                files = list(test_audio.glob(f"khaen_{technique}_*.wav"))
                if files:
                    batch_process_directory(test_audio, "khaen", technique)
        else:
            print("⚠ No test audio found, skipping processing")
    except Exception as e:
        print(f"⚠ Error processing recordings: {e}")
    
    # Step 3: Create training manifest
    print("\n[3/4] Creating training manifest...")
    try:
        from dataset_manager import IsanInstrumentDataset
        dataset = IsanInstrumentDataset("./dataset")
        manifest = dataset.create_training_manifest()
        print(f"✓ Manifest ready with {len(manifest)} recordings")
    except Exception as e:
        print(f"⚠ Error creating manifest: {e}")
    
    # Step 4: Train model
    print("\n[4/4] Training model...")
    try:
        from model_training import train_pipeline
        train_pipeline()
    except Exception as e:
        print(f"⚠ Error training model: {e}")
        print("This is expected if you don't have processed recordings yet.")
    
    print("\n" + "=" * 70)
    print("PIPELINE COMPLETE")
    print("=" * 70)


if __name__ == "__main__":
    run_complete_pipeline()
