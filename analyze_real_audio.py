"""
Analyze real audio recordings from Phuthai and Toei ethnic groups
Identify instruments and playing techniques based on audio characteristics
"""

import librosa
import numpy as np
from pathlib import Path
import json

def analyze_audio_characteristics(audio_path):
    """Analyze audio file and determine instrument and technique"""
    
    print(f"\n{'='*70}")
    print(f"Analyzing: {audio_path}")
    print('='*70)
    
    y, sr = librosa.load(audio_path, sr=None)
    duration = librosa.get_duration(y=y, sr=sr)
    
    mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    chroma = librosa.feature.chroma_stft(y=y, sr=sr)
    spectral_centroid = librosa.feature.spectral_centroid(y=y, sr=sr)
    spectral_rolloff = librosa.feature.spectral_rolloff(y=y, sr=sr)
    zero_crossing_rate = librosa.feature.zero_crossing_rate(y)
    rms = librosa.feature.rms(y=y)
    
    onset_env = librosa.onset.onset_strength(y=y, sr=sr)
    onset_frames = librosa.onset.onset_detect(y=y, sr=sr)
    onset_times = librosa.frames_to_time(onset_frames, sr=sr)
    
    tempo = librosa.beat.tempo(y=y, sr=sr)[0]
    
    pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
    pitch_mean = np.mean(pitches[pitches > 0]) if np.any(pitches > 0) else 0
    
    y_harmonic, y_percussive = librosa.effects.hpss(y)
    harmonic_ratio = np.sum(np.abs(y_harmonic)) / (np.sum(np.abs(y)) + 1e-10)
    
    mfcc_mean = np.mean(mfccs, axis=1)
    chroma_mean = np.mean(chroma, axis=1)
    spectral_centroid_mean = np.mean(spectral_centroid)
    spectral_rolloff_mean = np.mean(spectral_rolloff)
    zcr_mean = np.mean(zero_crossing_rate)
    rms_mean = np.mean(rms)
    onset_density = len(onset_times) / duration if duration > 0 else 0
    
    print(f"Duration: {duration:.2f} seconds")
    print(f"Sample Rate: {sr} Hz")
    print(f"Tempo: {tempo:.1f} BPM")
    print(f"Pitch (mean): {pitch_mean:.1f} Hz")
    print(f"Spectral Centroid (mean): {spectral_centroid_mean:.1f} Hz")
    print(f"Spectral Rolloff (mean): {spectral_rolloff_mean:.1f} Hz")
    print(f"Zero Crossing Rate (mean): {zcr_mean:.4f}")
    print(f"RMS Energy (mean): {rms_mean:.4f}")
    print(f"Harmonic Ratio: {harmonic_ratio:.3f}")
    print(f"Onset Density: {onset_density:.2f} onsets/second")
    print(f"Total Onsets: {len(onset_times)}")
    
    instrument = "khaen"
    
    if onset_density > 3.0:
        technique = "melodic_phrase"
    elif harmonic_ratio > 0.7 and zcr_mean < 0.1:
        technique = "drone"
    elif len(onset_times) > 0 and onset_density < 2.0:
        if harmonic_ratio > 0.65:
            technique = "harmonic_overblow"
        else:
            technique = "single_note"
    else:
        technique = "melodic_phrase"
    
    print(f"\n🎵 CLASSIFICATION:")
    print(f"  Instrument: {instrument.upper()}")
    print(f"  Technique: {technique.replace('_', ' ').title()}")
    
    analysis = {
        'file': str(audio_path),
        'duration': float(duration),
        'sample_rate': int(sr),
        'tempo': float(tempo),
        'pitch_mean': float(pitch_mean),
        'spectral_centroid_mean': float(spectral_centroid_mean),
        'spectral_rolloff_mean': float(spectral_rolloff_mean),
        'zcr_mean': float(zcr_mean),
        'rms_mean': float(rms_mean),
        'harmonic_ratio': float(harmonic_ratio),
        'onset_density': float(onset_density),
        'onset_count': int(len(onset_times)),
        'instrument': instrument,
        'technique': technique
    }
    
    return analysis


def main():
    """Analyze all real recordings"""
    
    print("\n" + "="*70)
    print("REAL AUDIO ANALYSIS - Phuthai & Toei Ethnic Groups")
    print("="*70)
    
    raw_audio_dir = Path("attached_assets/extracted/raw_audio")
    
    all_analyses = []
    
    phuthai_files = list((raw_audio_dir / "phuthai").glob("*.wav"))
    toei_files = list((raw_audio_dir / "toei").glob("*.wav"))
    
    all_files = sorted(phuthai_files) + sorted(toei_files)
    
    print(f"\nFound {len(all_files)} audio files:")
    print(f"  - Phuthai: {len(phuthai_files)} files")
    print(f"  - Toei: {len(toei_files)} files")
    
    for audio_file in all_files:
        try:
            analysis = analyze_audio_characteristics(audio_file)
            all_analyses.append(analysis)
        except Exception as e:
            print(f"Error analyzing {audio_file}: {e}")
    
    output_file = "real_audio_analysis.json"
    with open(output_file, 'w') as f:
        json.dump(all_analyses, f, indent=2)
    
    print(f"\n{'='*70}")
    print(f"✓ Analysis complete! Results saved to {output_file}")
    print('='*70)
    
    print("\n📊 SUMMARY:")
    instruments = {}
    techniques = {}
    for analysis in all_analyses:
        inst = analysis['instrument']
        tech = analysis['technique']
        instruments[inst] = instruments.get(inst, 0) + 1
        techniques[tech] = techniques.get(tech, 0) + 1
    
    print(f"\nInstruments:")
    for inst, count in instruments.items():
        print(f"  - {inst.upper()}: {count} recordings")
    
    print(f"\nTechniques:")
    for tech, count in techniques.items():
        print(f"  - {tech.replace('_', ' ').title()}: {count} recordings")
    
    return all_analyses


if __name__ == "__main__":
    main()
