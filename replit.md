# Isan Traditional Music Dataset

## Overview

AI-powered recognition system for traditional Isan musical instruments (Phin and Khaen) and their playing techniques. This project combines authentic field recordings with machine learning to preserve and analyze traditional music from Northeastern Thailand and Laos.

## Recent Changes

**2025-11-22**: Real Dataset Creation
- Processed 5 authentic field recordings from Phuthai and Toei ethnic groups
- All recordings are Khaen (bamboo mouth organ) with melodic phrase technique
- Feature extraction completed for all real recordings
- Training manifest updated with 10 total recordings (5 real + 5 synthetic)
- Dataset viewer workflow configured

## Project Architecture

### Core Components

1. **Dataset Manager** (`dataset_manager.py`)
   - Audio feature extraction using librosa
   - Metadata management with cultural context
   - Automatic directory structure creation
   - Supports Phin and Khaen instruments with various techniques

2. **Model Training** (`model_training.py`)
   - Random Forest and SVM classifiers
   - Train/validation/test split (70/15/15)
   - Feature preprocessing with StandardScaler
   - Performance metrics and model persistence

3. **Real Data Processing** (`process_real_dataset.py`)
   - Processes authentic recordings from ethnic groups
   - Creates culturally-accurate metadata
   - Integrates with existing dataset structure

4. **Analysis Tools** (`analyze_real_audio.py`)
   - Audio characteristic analysis
   - Instrument and technique classification
   - Statistical summaries

### Current Dataset

**Total Recordings**: 10
- **Real Data**: 5 authentic field recordings
  - Phuthai ethnic group: 4 recordings (Khaen melodic phrase, 74-164 sec each)
  - Toei ethnic group: 1 recording (Khaen melodic phrase)
- **Synthetic Data**: 5 test recordings
  - Khaen single note technique (~3 sec each)

**Instruments**: Currently 100% Khaen (mouth organ)
- Phin (lute) data pending collection

**Features Extracted**: 25-dimensional feature vectors
- MFCCs: 13 coefficients
- Chroma: 12 pitch classes
- Spectral: centroid, rolloff
- Temporal: zero-crossing rate, RMS energy

## User Preferences

- Focus on using **real, authentic data** from ethnic communities
- Prioritize **cultural accuracy** and ethical compliance
- Emphasis on **field recordings** over synthetic data
- Dataset structure should support easy expansion

## Workflows

- **Dataset Viewer**: Console display of dataset statistics and information
  - Command: `python view_dataset.py`
  - Shows recording counts, instrument/technique distribution, feature files

## File Structure

```
.
├── dataset/                    # Main dataset directory
│   ├── khaen/                 # Khaen instrument
│   │   ├── single_note/       # Synthetic test data
│   │   └── melodic_phrase/    # Real field recordings (5 files)
│   ├── phin/                  # Phin instrument (empty, awaiting data)
│   ├── processed_features/    # .npz feature files (5 files)
│   └── metadata/              
│       └── training_manifest.csv
├── attached_assets/
│   └── extracted/
│       └── raw_audio/         # Original audio sources
│           ├── phuthai/       # 4 recordings
│           └── toei/          # 1 recording
├── models/                    # Trained ML models
├── docs/                      # Comprehensive documentation
└── [processing scripts]       # Analysis and processing tools
```

## Data Sources

### Real Recordings (Primary)
- **Phuthai ethnic group**: Traditional Khaen performances (4 recordings, 74-164 seconds)
- **Toei ethnic group**: Traditional Khaen performances (1 recording)
- **Audio specs**: 16-bit mono WAV at 22.05 kHz
- **Cultural context**: Authentic field recordings with performer attribution

### Synthetic Data (Testing)
- Generated for initial testing and validation
- Simple waveforms representing basic techniques
- Used to validate pipeline before real data integration

## Next Steps

1. **Expand Real Dataset**
   - Collect more Phuthai and Toei recordings
   - Add other ethnic groups (Lao, Thai Isan, etc.)
   - Collect Phin (lute) recordings

2. **Model Training**
   - Train classifier on current 10 recordings
   - Evaluate performance metrics
   - Tune hyperparameters

3. **Data Augmentation**
   - Time stretching (±10%)
   - Pitch shifting (±2 semitones)
   - Background noise addition

4. **Web Interface**
   - Upload and classify new recordings
   - Visualization dashboard
   - Model performance metrics

## Ethical Guidelines

- All recordings require informed consent
- Performer attribution and cultural context documented
- Research and educational use only
- Fair compensation for performers
- Respect for cultural heritage

## Technical Stack

- **Python**: Core language
- **librosa**: Audio processing and feature extraction
- **scikit-learn**: Machine learning models
- **pandas**: Data manipulation
- **numpy**: Numerical computing
- **matplotlib**: Visualization

## Documentation

- `README.md`: Project overview and quick start
- `docs/ARCHITECTURE.md`: System design and components
- `docs/USAGE_GUIDE.md`: Detailed usage instructions
- `docs/API_REFERENCE.md`: API documentation
- `docs/DATASET_STATISTICS.md`: Current dataset statistics
- `docs/CONTRIBUTING.md`: Contribution guidelines
