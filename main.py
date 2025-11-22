
"""
Isan Traditional Music Dataset - Demo and Visualization
Demonstrates dataset creation, feature extraction, and analysis visualization
"""

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from dataset_manager import IsanInstrumentDataset


def visualize_dataset_structure():
    """Visualize the dataset structure and statistics"""
    
    print("=" * 70)
    print("ISAN TRADITIONAL MUSIC DATASET")
    print("Phin (Lute) and Khaen (Mouth Organ) Playing Style Recognition")
    print("=" * 70)
    
    # Initialize dataset
    dataset = IsanInstrumentDataset("./dataset")
    
    # Generate documentation
    dataset.generate_dataset_description()
    
    # Create example metadata entries
    print("\n" + "=" * 70)
    print("EXAMPLE METADATA ENTRIES")
    print("=" * 70)
    
    # Phin example
    phin_example = dataset.create_metadata_entry(
        instrument="phin",
        technique="fast_plucking",
        performer="Master Somchai Isan",
        recording_date="2025-11-20",
        location="Sakon Nakhon, Thailand",
        key="Isan pentatonic scale",
        tempo="♩=80",
        cultural_context="Lam Vang folk song",
        additional_info={
            "recording_environment": "Studio",
            "microphone": "Neumann U87",
            "string_material": "silk"
        }
    )
    
    print("\n📊 Phin Recording Metadata:")
    for key, value in phin_example.items():
        print(f"  {key}: {value}")
    
    # Khaen example
    khaen_example = dataset.create_metadata_entry(
        instrument="khaen",
        technique="harmonic_overblow",
        performer="Master Boonmee Khaen",
        recording_date="2025-10-15",
        location="Udon Thani, Thailand",
        key="Traditional Lao scale",
        tempo="♩=72",
        cultural_context="Mor Lam ritual music",
        additional_info={
            "khaen_size": "16 pipes",
            "tuning": "traditional",
            "recording_environment": "Field recording"
        }
    )
    
    print("\n📊 Khaen Recording Metadata:")
    for key, value in khaen_example.items():
        print(f"  {key}: {value}")
    
    # Visualize dataset structure
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Isan Traditional Music Dataset Overview', fontsize=16, fontweight='bold')
    
    # 1. Instrument distribution (example)
    ax1 = axes[0, 0]
    instruments = ['Phin', 'Khaen']
    counts = [4, 4]  # Number of technique categories
    colors = ['#FF6B6B', '#4ECDC4']
    ax1.bar(instruments, counts, color=colors, alpha=0.7, edgecolor='black')
    ax1.set_ylabel('Number of Technique Categories', fontweight='bold')
    ax1.set_title('Instrument Coverage', fontweight='bold')
    ax1.grid(axis='y', alpha=0.3)
    
    # 2. Phin techniques
    ax2 = axes[0, 1]
    phin_techniques = ['Fast\nPlucking', 'Legato', 'Vibrato', 'Harmonic\nPlucking']
    ax2.barh(phin_techniques, [1, 1, 1, 1], color='#FF6B6B', alpha=0.7, edgecolor='black')
    ax2.set_xlabel('Technique Categories', fontweight='bold')
    ax2.set_title('Phin Playing Techniques', fontweight='bold')
    ax2.grid(axis='x', alpha=0.3)
    
    # 3. Khaen techniques
    ax3 = axes[1, 0]
    khaen_techniques = ['Single\nNote', 'Harmonic\nOverblow', 'Drone', 'Melodic\nPhrase']
    ax3.barh(khaen_techniques, [1, 1, 1, 1], color='#4ECDC4', alpha=0.7, edgecolor='black')
    ax3.set_xlabel('Technique Categories', fontweight='bold')
    ax3.set_title('Khaen Playing Techniques', fontweight='bold')
    ax3.grid(axis='x', alpha=0.3)
    
    # 4. Feature extraction pipeline
    ax4 = axes[1, 1]
    ax4.axis('off')
    feature_text = """
    FEATURE EXTRACTION PIPELINE
    
    Audio Input (44.1kHz, 24-bit)
           ↓
    ┌──────────────────────┐
    │   Spectral Features  │
    │  • MFCCs (13 coeff)  │
    │  • Chroma (12 bins)  │
    │  • Spectral centroid │
    │  • Spectral rolloff  │
    └──────────────────────┘
           ↓
    ┌──────────────────────┐
    │  Temporal Features   │
    │  • Zero-crossing     │
    │  • RMS energy        │
    │  • Onset detection   │
    └──────────────────────┘
           ↓
    ┌──────────────────────┐
    │   Pitch & Tempo      │
    │  • Pitch tracking    │
    │  • Tempo estimation  │
    └──────────────────────┘
           ↓
    Feature Vector (25-dim)
    """
    ax4.text(0.1, 0.5, feature_text, fontsize=10, family='monospace',
             verticalalignment='center', bbox=dict(boxstyle='round', 
             facecolor='wheat', alpha=0.3))
    
    plt.tight_layout()
    
    # Save visualization
    output_dir = Path("./dataset/metadata")
    output_dir.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_dir / "dataset_overview.png", dpi=300, bbox_inches='tight')
    print(f"\n✓ Visualization saved to {output_dir / 'dataset_overview.png'}")
    
    plt.show()
    
    # Print summary
    print("\n" + "=" * 70)
    print("DATASET SUMMARY")
    print("=" * 70)
    print(f"📁 Dataset Location: ./dataset")
    print(f"🎵 Instruments: Phin (4 techniques), Khaen (4 techniques)")
    print(f"📊 Feature Dimension: 25 (13 MFCC + 12 Chroma)")
    print(f"🎤 Audio Specs: 44.1kHz, 24-bit WAV")
    print(f"✅ Ethical Compliance: Consent required, cultural attribution")
    print(f"📚 Documentation: dataset/metadata/dataset_description.md")
    
    print("\n" + "=" * 70)
    print("NEXT STEPS")
    print("=" * 70)
    print("1. Add audio recordings (.wav) to technique directories")
    print("2. Process recordings: dataset.process_recording(audio_path, metadata)")
    print("3. Train models: python model_training.py")
    print("4. Evaluate performance and iterate")
    
    print("\n✅ Dataset infrastructure ready for use!")


if __name__ == "__main__":
    visualize_dataset_structure()
