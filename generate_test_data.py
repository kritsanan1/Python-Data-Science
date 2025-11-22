
"""
Generate synthetic audio samples for testing the pipeline
"""

import numpy as np
import soundfile as sf
from pathlib import Path

def generate_synthetic_audio(
    output_path: str,
    duration: float = 3.0,
    sample_rate: int = 44100,
    frequency: float = 440.0,
    instrument_type: str = "phin"
):
    """Generate a simple synthetic audio signal"""
    
    t = np.linspace(0, duration, int(sample_rate * duration))
    
    if instrument_type == "phin":
        # Plucked string-like sound with harmonics
        signal = (
            0.5 * np.sin(2 * np.pi * frequency * t) +
            0.3 * np.sin(2 * np.pi * frequency * 2 * t) +
            0.1 * np.sin(2 * np.pi * frequency * 3 * t)
        )
        # Add pluck envelope
        envelope = np.exp(-3 * t)
        signal = signal * envelope
        
    else:  # khaen
        # Sustained drone-like sound
        signal = (
            0.4 * np.sin(2 * np.pi * frequency * t) +
            0.3 * np.sin(2 * np.pi * frequency * 1.5 * t) +
            0.2 * np.sin(2 * np.pi * frequency * 2 * t)
        )
    
    # Normalize
    signal = signal / np.max(np.abs(signal)) * 0.8
    
    # Save as WAV
    sf.write(output_path, signal, sample_rate, subtype='PCM_24')
    print(f"✓ Generated: {output_path}")


def generate_test_dataset():
    """Generate a complete test dataset"""
    
    base_path = Path("./test_audio")
    base_path.mkdir(exist_ok=True)
    
    # Phin techniques
    phin_configs = [
        ("fast_plucking", 523.25, 1.5),   # C5, short
        ("legato", 440.0, 3.0),            # A4, sustained
        ("vibrato", 493.88, 2.5),          # B4, medium
        ("harmonic_plucking", 659.25, 2.0) # E5, medium
    ]
    
    # Khaen techniques
    khaen_configs = [
        ("single_note", 349.23, 2.0),       # F4
        ("harmonic_overblow", 523.25, 3.0), # C5
        ("drone", 293.66, 4.0),             # D4, long
        ("melodic_phrase", 392.0, 2.5)      # G4
    ]
    
    print("Generating Phin samples...")
    for technique, freq, duration in phin_configs:
        for i in range(3):  # 3 samples per technique
            output_path = base_path / f"phin_{technique}_{i+1}.wav"
            generate_synthetic_audio(
                output_path,
                duration=duration,
                frequency=freq * (1 + 0.05 * i),  # Slight variation
                instrument_type="phin"
            )
    
    print("\nGenerating Khaen samples...")
    for technique, freq, duration in khaen_configs:
        for i in range(3):  # 3 samples per technique
            output_path = base_path / f"khaen_{technique}_{i+1}.wav"
            generate_synthetic_audio(
                output_path,
                duration=duration,
                frequency=freq * (1 + 0.05 * i),
                instrument_type="khaen"
            )
    
    print(f"\n✓ Test dataset generated in: {base_path}")
    print(f"  Total files: 24 (12 Phin + 12 Khaen)")


def generate_test_samples():
    """Generate test samples for pipeline testing"""
    generate_test_dataset()


if __name__ == "__main__":
    generate_test_dataset()
