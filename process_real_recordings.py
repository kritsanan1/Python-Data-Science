"""
Process real audio recordings from extracted archives
Automatically detects and processes Phin and Khaen recordings
"""

from pathlib import Path
from dataset_manager import IsanInstrumentDataset
import re

def detect_instrument_and_technique(filename: str, parent_folder: str = ""):
    """
    Detect instrument and technique from filename and folder structure
    Returns: (instrument, technique) or (None, None) if not detected
    """
    filename_lower = filename.lower()
    parent_lower = parent_folder.lower()

    # Instrument detection from filename
    instrument = None
    if 'phin' in filename_lower or 'พิณ' in filename_lower:
        instrument = 'phin'
    elif 'khaen' in filename_lower or 'แคน' in filename_lower or 'khene' in filename_lower:
        instrument = 'khaen'
    
    # Detect from ethnic group folders (common in field recordings)
    # Phuthai, Toei, Lao groups commonly use Khaen
    # Some use Phin as well - default to khaen for these folders
    if not instrument:
        if any(group in parent_lower for group in ['phuthai', 'lao', 'khmer', 'toei']):
            # These groups use both, but khaen is more common
            # Default to khaen unless filename suggests otherwise
            instrument = 'khaen'
        elif 'kaleang' in parent_lower:
            instrument = 'phin'  # Kaleang more associated with stringed instruments

    if not instrument:
        return None, None

    # Technique detection
    technique = None

    if instrument == 'phin':
        if any(x in filename_lower for x in ['fast', 'rapid', 'quick']):
            technique = 'fast_plucking'
        elif any(x in filename_lower for x in ['legato', 'smooth', 'connected']):
            technique = 'legato'
        elif any(x in filename_lower for x in ['vibrato', 'tremolo']):
            technique = 'vibrato'
        elif any(x in filename_lower for x in ['harmonic', 'overtone']):
            technique = 'harmonic_plucking'
        else:
            technique = 'fast_plucking'  # default

    elif instrument == 'khaen':
        if any(x in filename_lower for x in ['single', 'note', 'solo']):
            technique = 'single_note'
        elif any(x in filename_lower for x in ['harmonic', 'overblow', 'overtone']):
            technique = 'harmonic_overblow'
        elif any(x in filename_lower for x in ['drone', 'sustained']):
            technique = 'drone'
        elif any(x in filename_lower for x in ['melodic', 'melody', 'phrase']):
            technique = 'melodic_phrase'
        else:
            technique = 'single_note'  # default

    return instrument, technique


def process_real_recordings(audio_dir: str = "attached_assets"):
    """Process all real audio recordings from extracted archives"""

    print("=" * 70)
    print("PROCESSING REAL AUDIO RECORDINGS")
    print("=" * 70)

    dataset = IsanInstrumentDataset("./dataset")
    audio_path = Path(audio_dir)

    # Find all WAV files recursively
    audio_files = list(audio_path.rglob("*.wav")) + list(audio_path.rglob("*.WAV"))

    if not audio_files:
        print(f"\n⚠ No WAV files found in {audio_dir}")
        print("Checking for other audio formats...")
        audio_files = (
            list(audio_path.rglob("*.mp3")) + 
            list(audio_path.rglob("*.flac")) +
            list(audio_path.rglob("*.ogg"))
        )

    if not audio_files:
        print("⚠ No audio files found. Please extract the archives first.")
        return

    print(f"\nFound {len(audio_files)} audio files\n")

    processed = 0
    skipped = 0
    errors = 0

    for i, audio_file in enumerate(audio_files, 1):
        print(f"[{i}/{len(audio_files)}] {audio_file.name}")

        # Detect instrument and technique
        parent_folder = audio_file.parent.name
        instrument, technique = detect_instrument_and_technique(audio_file.name, parent_folder)

        if not instrument or not technique:
            print(f"  ⚠ Could not detect instrument/technique, skipping")
            skipped += 1
            continue

        print(f"  Detected: {instrument} - {technique}")

        # Create metadata
        metadata = dataset.create_metadata_entry(
            instrument=instrument,
            technique=technique,
            performer=f"Field Recording {i}",
            recording_date="2025-11-22",
            location="Isan Region, Thailand",
            key="Traditional scale",
            tempo="Variable",
            cultural_context="Authentic field recording",
            additional_info={
                "source": "Real recording",
                "original_filename": audio_file.name,
                "recording_type": "field"
            }
        )

        try:
            features, feature_vector = dataset.process_recording(
                audio_path=str(audio_file),
                metadata=metadata,
                save_features=True
            )
            print(f"  ✓ Processed successfully")
            print(f"    Feature vector: {feature_vector.shape}")
            processed += 1
        except Exception as e:
            print(f"  ✗ Error: {e}")
            errors += 1

        print()

    print("=" * 70)
    print("PROCESSING SUMMARY")
    print("=" * 70)
    print(f"Total files: {len(audio_files)}")
    print(f"Processed: {processed}")
    print(f"Skipped: {skipped}")
    print(f"Errors: {errors}")

    if processed > 0:
        print("\n✓ Creating training manifest...")
        manifest = dataset.create_training_manifest()
        print(f"\n✓ Ready for training with {len(manifest)} recordings!")


def process_by_directory_structure():
    """
    Process recordings organized in directories by instrument/technique
    Example structure:
      attached_assets/raw_audio/phin/fast_plucking/*.wav
      attached_assets/raw_audio/khaen/drone/*.wav
    """

    print("=" * 70)
    print("PROCESSING ORGANIZED AUDIO RECORDINGS")
    print("=" * 70)

    dataset = IsanInstrumentDataset("./dataset")
    base_path = Path("attached_assets")

    processed = 0

    # Process Phin recordings
    for technique in dataset.phin_techniques:
        technique_dirs = list(base_path.rglob(f"*phin*/{technique}")) + \
                        list(base_path.rglob(f"*/{technique}"))

        for technique_dir in technique_dirs:
            audio_files = list(technique_dir.glob("*.wav")) + \
                         list(technique_dir.glob("*.WAV"))

            if audio_files:
                print(f"\nProcessing Phin - {technique}: {len(audio_files)} files")

                for audio_file in audio_files:
                    metadata = dataset.create_metadata_entry(
                        instrument="phin",
                        technique=technique,
                        performer="Traditional Musician",
                        recording_date="2025-11-22",
                        location="Isan, Thailand",
                        key="Isan pentatonic scale",
                        tempo="Traditional",
                        cultural_context="Authentic performance",
                        additional_info={
                            "source": "Real recording",
                            "original_path": str(audio_file)
                        }
                    )

                    try:
                        dataset.process_recording(
                            audio_path=str(audio_file),
                            metadata=metadata,
                            save_features=True
                        )
                        processed += 1
                        print(f"  ✓ {audio_file.name}")
                    except Exception as e:
                        print(f"  ✗ {audio_file.name}: {e}")

    # Process Khaen recordings
    for technique in dataset.khaen_techniques:
        technique_dirs = list(base_path.rglob(f"*khaen*/{technique}")) + \
                        list(base_path.rglob(f"*/{technique}"))

        for technique_dir in technique_dirs:
            audio_files = list(technique_dir.glob("*.wav")) + \
                         list(technique_dir.glob("*.WAV"))

            if audio_files:
                print(f"\nProcessing Khaen - {technique}: {len(audio_files)} files")

                for audio_file in audio_files:
                    metadata = dataset.create_metadata_entry(
                        instrument="khaen",
                        technique=technique,
                        performer="Traditional Musician",
                        recording_date="2025-11-22",
                        location="Isan, Thailand",
                        key="Traditional Lao scale",
                        tempo="Traditional",
                        cultural_context="Authentic performance",
                        additional_info={
                            "source": "Real recording",
                            "original_path": str(audio_file)
                        }
                    )

                    try:
                        dataset.process_recording(
                            audio_path=str(audio_file),
                            metadata=metadata,
                            save_features=True
                        )
                        processed += 1
                        print(f"  ✓ {audio_file.name}")
                    except Exception as e:
                        print(f"  ✗ {audio_file.name}: {e}")

    if processed > 0:
        print(f"\n✓ Processed {processed} recordings")
        print("✓ Creating training manifest...")
        dataset.create_training_manifest()


def process_recordings():
    """Process all real recordings from extracted archives"""

    dataset = IsanInstrumentDataset("./dataset")

    # Look for audio files in multiple possible locations
    audio_dirs = [
        Path("attached_assets/raw_audio"),
        Path("attached_assets/synthetic_audio"),
        Path("attached_assets")  # Fallback to check attached_assets directly
    ]

    all_audio_files = []
    for audio_dir in audio_dirs:
        if audio_dir.exists():
            all_audio_files.extend(list(audio_dir.rglob("*.wav")))
            all_audio_files.extend(list(audio_dir.rglob("*.WAV")))

    if not all_audio_files:
        print("\n⚠ No WAV files found in any of the specified directories.")
        print("Checking for other audio formats...")
        for audio_dir in audio_dirs:
            if audio_dir.exists():
                all_audio_files.extend(list(audio_dir.rglob("*.mp3")))
                all_audio_files.extend(list(audio_dir.rglob("*.flac")))
                all_audio_files.extend(list(audio_dir.rglob("*.ogg")))

    if not all_audio_files:
        print("⚠ No audio files found. Please ensure archives are extracted or audio files are present.")
        return

    print(f"\nFound {len(all_audio_files)} audio files\n")

    processed = 0
    skipped = 0
    errors = 0

    for i, audio_file in enumerate(all_audio_files, 1):
        print(f"[{i}/{len(all_audio_files)}] {audio_file.name}")

        parent_folder = audio_file.parent.name
        instrument, technique = detect_instrument_and_technique(audio_file.name, parent_folder)

        if not instrument or not technique:
            print(f"  ⚠ Could not detect instrument/technique, skipping")
            skipped += 1
            continue

        print(f"  Detected: {instrument} - {technique}")

        metadata = dataset.create_metadata_entry(
            instrument=instrument,
            technique=technique,
            performer=f"Field Recording {i}",
            recording_date="2025-11-22",
            location="Isan Region, Thailand",
            key="Traditional scale",
            tempo="Variable",
            cultural_context="Authentic field recording",
            additional_info={
                "source": "Real recording",
                "original_filename": audio_file.name,
                "recording_type": "field"
            }
        )

        try:
            features, feature_vector = dataset.process_recording(
                audio_path=str(audio_file),
                metadata=metadata,
                save_features=True
            )
            print(f"  ✓ Processed successfully")
            print(f"    Feature vector: {feature_vector.shape}")
            processed += 1
        except Exception as e:
            print(f"  ✗ Error: {e}")
            errors += 1
        print()

    print("=" * 70)
    print("PROCESSING SUMMARY")
    print("=" * 70)
    print(f"Total files: {len(all_audio_files)}")
    print(f"Processed: {processed}")
    print(f"Skipped: {skipped}")
    print(f"Errors: {errors}")

    if processed > 0:
        print("\n✓ Creating training manifest...")
        manifest = dataset.create_training_manifest()
        print(f"\n✓ Ready for training with {len(manifest)} recordings!")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--structured":
        process_by_directory_structure()
    else:
        process_real_recordings()