"""
Complete end-to-end pipeline for dataset creation and model training
Handles real recordings from extracted archives
"""

import sys
from pathlib import Path

def extract_archives():
    """Extract tar.gz archives if not already extracted"""
    print("\n[STEP 1] Extracting archives...")

    archives = [
        "attached_assets/raw_audio.tar_1763806524441.gz",
        "attached_assets/spectrograms.tar_1763806524443.gz",
        "attached_assets/synthetic_audio.tar_1763806524443.gz"
    ]

    import subprocess
    extracted = 0

    for archive in archives:
        if Path(archive).exists():
            print(f"  Extracting {Path(archive).name}...")
            try:
                subprocess.run(
                    ["tar", "-xzf", archive, "-C", "attached_assets"],
                    check=True,
                    capture_output=True
                )
                extracted += 1
                print(f"  ✓ Extracted")
            except Exception as e:
                print(f"  ⚠ Error: {e}")

    if extracted > 0:
        print(f"✓ Extracted {extracted} archives")
    else:
        print("⚠ No archives found or already extracted")


def process_real_recordings():
    """Process real audio recordings"""
    print("\n[STEP 2] Processing real recordings...")

    # Check if there are any audio files to process
    audio_dirs = [
        Path("test_audio"),  # Generated test data
        Path("attached_assets/extracted/raw_audio"),  # Extracted real recordings
        Path("attached_assets/raw_audio"),
        Path("attached_assets/synthetic_audio"),
        Path("attached_assets")  # Fallback to check attached_assets directly
    ]

    found_audio = False
    for audio_dir in audio_dirs:
        if audio_dir.exists():
            wav_files = list(audio_dir.rglob("*.wav"))
            if wav_files:
                found_audio = True
                print(f"  Found {len(wav_files)} audio files in {audio_dir}")
                break

    if not found_audio:
        print("  ⚠ No audio files found. Generating test data...")
        try:
            from generate_test_data import generate_test_samples
            generate_test_samples()
        except Exception as e:
            print(f"  ⚠ Could not generate test data: {e}")

    try:
        from process_real_recordings import process_recordings
        process_recordings()
    except Exception as e:
        print(f"⚠ Error processing recordings: {e}")
        import traceback
        traceback.print_exc()


def create_manifest():
    """Create training manifest"""
    print("\n[STEP 3] Creating training manifest...")

    try:
        from dataset_manager import IsanInstrumentDataset
        dataset = IsanInstrumentDataset("./dataset")
        manifest = dataset.create_training_manifest()

        if len(manifest) > 0:
            print(f"✓ Manifest created with {len(manifest)} recordings")
        else:
            print("⚠ No recordings found in dataset")
    except Exception as e:
        print(f"⚠ Error creating manifest: {e}")


def train_model():
    """Train the classification model"""
    print("\n[STEP 4] Training model...")

    try:
        from model_training import train_pipeline
        train_pipeline()
    except Exception as e:
        print(f"⚠ Error training model: {e}")
        print("This is expected if you don't have enough processed recordings yet.")
        import traceback
        traceback.print_exc()


def run_complete_pipeline():
    """Execute the full pipeline"""

    print("=" * 70)
    print("ISAN MUSIC AI - COMPLETE PIPELINE")
    print("Real Recording Processing & Model Training")
    print("=" * 70)

    # Step 1: Extract archives
    extract_archives()

    # Step 2: Process recordings
    process_real_recordings()

    # Step 3: Create manifest
    create_manifest()

    # Step 4: Train model
    train_model()

    print("\n" + "=" * 70)
    print("PIPELINE COMPLETE")
    print("=" * 70)
    print("\nNext steps:")
    print("1. Check dataset/processed_features/ for extracted features")
    print("2. Review dataset/metadata/training_manifest.csv")
    print("3. Check models/ for trained model files")
    print("4. Use the model for predictions on new recordings")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--skip-extract":
        print("Skipping archive extraction...")
        process_real_recordings()
        create_manifest()
        train_model()
    else:
        run_complete_pipeline()