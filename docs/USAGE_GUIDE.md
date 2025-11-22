
# Usage Guide

## Table of Contents
1. [Quick Start](#quick-start)
2. [Dataset Setup](#dataset-setup)
3. [Processing Recordings](#processing-recordings)
4. [Training Models](#training-models)
5. [Making Predictions](#making-predictions)
6. [Batch Processing](#batch-processing)
7. [Advanced Usage](#advanced-usage)

---

## Quick Start

### 1. Initialize Dataset

```python
from dataset_manager import IsanInstrumentDataset

# Create dataset infrastructure
dataset = IsanInstrumentDataset("./dataset")
dataset.generate_dataset_description()
```

### 2. Process a Single Recording

```python
# Create metadata
metadata = dataset.create_metadata_entry(
    instrument="phin",
    technique="fast_plucking",
    performer="Master Somchai",
    recording_date="2025-11-20",
    location="Sakon Nakhon",
    key="Isan pentatonic scale",
    tempo="♩=80",
    cultural_context="Lam Vang folk song"
)

# Process audio
features, vector = dataset.process_recording(
    audio_path="path/to/recording.wav",
    metadata=metadata,
    save_features=True
)
```

### 3. Train Model

```bash
python model_training.py
```

---

## Dataset Setup

### Directory Structure

The dataset automatically creates this structure:

```
dataset/
├── phin/
│   ├── fast_plucking/
│   ├── legato/
│   ├── vibrato/
│   └── harmonic_plucking/
├── khaen/
│   ├── single_note/
│   ├── harmonic_overblow/
│   ├── drone/
│   └── melodic_phrase/
├── processed_features/
├── annotations/
└── metadata/
```

### Adding Recordings

1. **Prepare audio files** (44.1kHz, 24-bit WAV recommended)
2. **Create metadata** for each recording
3. **Process recordings** to extract features

---

## Processing Recordings

### Single Recording

```python
from dataset_manager import IsanInstrumentDataset

dataset = IsanInstrumentDataset()

# Define metadata
metadata = dataset.create_metadata_entry(
    instrument="khaen",
    technique="drone",
    performer="Master Boonmee",
    recording_date="2025-10-15",
    location="Udon Thani",
    key="Traditional Lao scale",
    tempo="♩=72",
    cultural_context="Mor Lam ritual music",
    additional_info={
        "khaen_size": "16 pipes",
        "recording_environment": "Field recording"
    }
)

# Process
features, vector = dataset.process_recording(
    audio_path="recording.wav",
    metadata=metadata
)

print(f"Feature dimension: {len(vector)}")  # Should be 25
```

### Batch Processing

```python
from pathlib import Path
from dataset_manager import IsanInstrumentDataset

dataset = IsanInstrumentDataset()
audio_dir = Path("raw_recordings/phin/fast_plucking")

for audio_file in audio_dir.glob("*.wav"):
    metadata = dataset.create_metadata_entry(
        instrument="phin",
        technique="fast_plucking",
        performer=f"Performer_{audio_file.stem}",
        recording_date="2025-11-22",
        location="Thailand",
        key="Isan pentatonic",
        tempo="♩=80",
        cultural_context="Traditional music"
    )
    
    dataset.process_recording(
        audio_path=str(audio_file),
        metadata=metadata,
        save_features=True
    )
    print(f"✓ Processed: {audio_file.name}")
```

### Using the Pipeline Script

```bash
# Process all recordings in organized directories
python process_real_recordings.py

# Or use the complete pipeline
python run_pipeline.py --skip-extract
```

---

## Training Models

### Basic Training

```python
from model_training import train_pipeline

# Train with default settings
train_pipeline()
```

This will:
1. Load all processed features
2. Split data (70% train, 15% val, 15% test)
3. Train Random Forest classifier
4. Evaluate on test set
5. Save model to `models/technique_classifier.pkl`

### Custom Training

```python
from model_training import TechniqueClassifier

classifier = TechniqueClassifier("./dataset")

# Load data
X_train, X_val, X_test, y_train, y_val, y_test = classifier.prepare_data()

# Train
metrics = classifier.train(X_train, y_train, X_val, y_val)
print(f"Validation accuracy: {metrics['val_accuracy']:.2%}")

# Evaluate
test_metrics = classifier.evaluate(X_test, y_test)
print(f"Test accuracy: {test_metrics['accuracy']:.2%}")

# Save
classifier.save_model("models/my_model.pkl")
```

---

## Making Predictions

### Load Trained Model

```python
from model_training import TechniqueClassifier
from dataset_manager import IsanInstrumentDataset

# Load model
classifier = TechniqueClassifier()
classifier.load_model("models/technique_classifier.pkl")

# Extract features from new recording
dataset = IsanInstrumentDataset()
features, vector = dataset.extract_features("new_recording.wav")

# Predict
prediction = classifier.model.predict([vector])[0]
probabilities = classifier.model.predict_proba([vector])[0]

print(f"Predicted technique: {prediction}")
print(f"Confidence: {max(probabilities):.2%}")
```

### Batch Prediction

```python
import numpy as np
from pathlib import Path

test_files = list(Path("test_recordings").glob("*.wav"))
predictions = []

for audio_file in test_files:
    features, vector = dataset.extract_features(str(audio_file))
    pred = classifier.model.predict([vector])[0]
    predictions.append({
        'file': audio_file.name,
        'prediction': pred
    })
    print(f"{audio_file.name}: {pred}")
```

---

## Batch Processing

### Using `process_real_recordings.py`

Process recordings organized by directory:

```
raw_audio/
├── phin/
│   ├── fast_plucking/
│   │   └── *.wav
│   └── vibrato/
│       └── *.wav
└── khaen/
    └── drone/
        └── *.wav
```

Run:
```bash
python process_real_recordings.py
```

### Using `run_pipeline.py`

Complete end-to-end pipeline:

```bash
# Full pipeline (extract archives, process, train)
python run_pipeline.py

# Skip archive extraction
python run_pipeline.py --skip-extract

# Process only, no training
python run_pipeline.py --skip-extract --skip-train
```

---

## Advanced Usage

### Custom Feature Extraction

```python
import librosa
import numpy as np

def extract_custom_features(audio_path):
    y, sr = librosa.load(audio_path, sr=44100)
    
    # Custom features
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
    pitch = librosa.yin(y, fmin=80, fmax=400)
    
    return {
        'tempo': tempo,
        'pitch_mean': np.mean(pitch),
        'pitch_std': np.std(pitch)
    }
```

### Cross-Validation

```python
from sklearn.model_selection import cross_val_score
from model_training import TechniqueClassifier

classifier = TechniqueClassifier()
X, y, _ = classifier.load_dataset()

# 5-fold cross-validation
scores = cross_val_score(
    classifier.model,
    X, y,
    cv=5,
    scoring='accuracy'
)

print(f"CV Accuracy: {scores.mean():.2%} (+/- {scores.std():.2%})")
```

### Hyperparameter Tuning

```python
from sklearn.model_selection import GridSearchCV
from sklearn.ensemble import RandomForestClassifier

param_grid = {
    'n_estimators': [100, 200, 300],
    'max_depth': [10, 20, 30],
    'min_samples_split': [2, 5, 10]
}

grid_search = GridSearchCV(
    RandomForestClassifier(random_state=42),
    param_grid,
    cv=5,
    scoring='f1_weighted'
)

grid_search.fit(X_train, y_train)
print(f"Best parameters: {grid_search.best_params_}")
```

### Generate Training Manifest

```python
dataset = IsanInstrumentDataset()
manifest = dataset.create_training_manifest()

print(f"Total recordings: {len(manifest)}")
print(f"Phin: {len(manifest[manifest['instrument'] == 'phin'])}")
print(f"Khaen: {len(manifest[manifest['instrument'] == 'khaen'])}")

# Save manifest
manifest.to_csv("dataset/metadata/training_manifest.csv", index=False)
```

---

## Troubleshooting

### No audio files found
- Check file extensions (.wav, .WAV)
- Verify directory structure matches expected layout
- Ensure archives are extracted

### Feature extraction errors
- Verify audio files are not corrupted
- Check sample rate (44.1kHz recommended)
- Ensure librosa is properly installed

### Training fails with "tuple index out of range"
- Need at least 3 recordings per class for train/val/test split
- Generate test data: `python generate_test_data.py`
- Process more recordings

---

## Next Steps

1. **Collect more data**: Add diverse recordings
2. **Experiment with features**: Try different audio features
3. **Tune hyperparameters**: Optimize model performance
4. **Evaluate on real data**: Test with field recordings
5. **Deploy model**: Use for production predictions
