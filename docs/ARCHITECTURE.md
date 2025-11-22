
# Architecture Overview

## System Design

The Isan Traditional Music Dataset project follows a modular architecture designed for:
- **Scalability**: Easy to add new instruments and techniques
- **Reproducibility**: Complete processing pipeline
- **Extensibility**: Pluggable feature extractors and models
- **Maintainability**: Clear separation of concerns

---

## Component Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    User Interface                        │
│  (CLI scripts: main.py, run_pipeline.py, etc.)          │
└─────────────────┬───────────────────────────────────────┘
                  │
┌─────────────────▼───────────────────────────────────────┐
│              Core Components                             │
│  ┌──────────────────┐      ┌─────────────────────┐     │
│  │ Dataset Manager  │◄────►│ Model Training      │     │
│  │ (dataset_manager)│      │ (model_training)    │     │
│  └──────────────────┘      └─────────────────────┘     │
│           │                          │                   │
│           ▼                          ▼                   │
│  ┌──────────────────┐      ┌─────────────────────┐     │
│  │ Feature          │      │ Classifier          │     │
│  │ Extraction       │      │ (Random Forest)     │     │
│  └──────────────────┘      └─────────────────────┘     │
└──────────────────────────────────────────────────────────┘
                  │
┌─────────────────▼───────────────────────────────────────┐
│                    Data Layer                            │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐             │
│  │ Raw      │  │ Features │  │ Models   │             │
│  │ Audio    │  │ (.npz)   │  │ (.pkl)   │             │
│  └──────────┘  └──────────┘  └──────────┘             │
└─────────────────────────────────────────────────────────┘
```

---

## Module Breakdown

### 1. Dataset Manager (`dataset_manager.py`)

**Responsibilities:**
- Dataset structure creation
- Audio file processing
- Feature extraction
- Metadata management
- Training manifest generation

**Key Classes:**
- `IsanInstrumentDataset`: Main dataset interface

**Features:**
- Automatic directory structure creation
- Metadata schema validation
- Feature persistence (NPZ format)
- CSV manifest generation

---

### 2. Model Training (`model_training.py`)

**Responsibilities:**
- Data loading and preprocessing
- Train/validation/test splitting
- Model training
- Model evaluation
- Model persistence

**Key Classes:**
- `TechniqueClassifier`: Classifier wrapper

**Algorithm:**
- Random Forest Classifier (scikit-learn)
- 100 trees, max depth 20
- Stratified train/val/test split (70/15/15)

**Metrics:**
- Accuracy
- F1-score (weighted)
- Confusion matrix
- Per-class precision/recall

---

### 3. Feature Extraction Pipeline

**Audio Processing Flow:**

```
Audio File (.wav)
      │
      ▼
┌─────────────────┐
│ Load Audio      │  librosa.load()
│ (44.1kHz)       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ MFCC Extraction │  13 coefficients
│ (Timbre)        │  20ms frames, 10ms hop
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Chroma Features │  12 pitch classes
│ (Harmony)       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Spectral        │  Centroid, rolloff
│ Features        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Temporal        │  ZCR, RMS energy
│ Features        │
└────────┬────────┘
         │
         ▼
Feature Vector (25-dim)
```

**Feature Dimensions:**
- MFCCs: 13 (mean across time)
- Chroma: 12 (mean across time)
- Spectral Centroid: 1
- Spectral Rolloff: 1
- Zero Crossing Rate: 1
- RMS Energy: 1
- **Total: 25 features**

---

### 4. Data Storage

**File Organization:**

```
dataset/
├── phin/                      # Instrument-specific
│   ├── fast_plucking/        # Technique-specific
│   │   ├── recording1.wav    # Raw audio
│   │   └── recording1_metadata.json
│   └── ...
├── khaen/
│   └── ...
├── processed_features/        # Extracted features
│   ├── recording1_features.npz
│   └── recording1_features.features.json
└── metadata/
    ├── dataset_description.md
    └── training_manifest.csv
```

**File Formats:**
- **Audio**: WAV (uncompressed, 44.1kHz, 24-bit recommended)
- **Features**: NumPy NPZ (compressed array storage)
- **Metadata**: JSON (human-readable)
- **Manifest**: CSV (tabular data)
- **Models**: Pickle (scikit-learn serialization)

---

## Data Flow

### Training Pipeline

```
1. Raw Audio Files
   │
   ▼
2. Feature Extraction
   │ (dataset_manager.extract_features)
   ▼
3. Feature Storage
   │ (.npz files)
   ▼
4. Training Manifest
   │ (CSV index)
   ▼
5. Model Training
   │ (model_training.train_pipeline)
   ▼
6. Trained Model
   │ (.pkl file)
   ▼
7. Evaluation Metrics
   (accuracy, F1, confusion matrix)
```

### Inference Pipeline

```
1. New Audio File
   │
   ▼
2. Feature Extraction
   │ (dataset_manager.extract_features)
   ▼
3. Feature Vector (25-dim)
   │
   ▼
4. Model Prediction
   │ (classifier.predict)
   ▼
5. Technique Label + Confidence
```

---

## Key Design Patterns

### 1. Factory Pattern
- `create_metadata_entry()`: Standardized metadata creation
- Ensures consistency across recordings

### 2. Pipeline Pattern
- `run_pipeline.py`: Sequential processing steps
- Modular, reusable pipeline stages

### 3. Strategy Pattern
- Pluggable feature extractors
- Easy to add new audio features

### 4. Repository Pattern
- `IsanInstrumentDataset`: Data access abstraction
- Hides storage implementation details

---

## Scalability Considerations

### Adding New Instruments

1. Update `INSTRUMENTS` list in `dataset_manager.py`
2. Define technique list (e.g., `sawduang_techniques`)
3. Dataset structure auto-created

### Adding New Techniques

1. Add to instrument's technique list
2. Process recordings with new technique label
3. Retrain model

### Adding New Features

```python
# In dataset_manager.py, modify extract_features()
def extract_features(self, audio_path):
    # ... existing features ...
    
    # Add custom feature
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
    features['tempo'] = float(tempo)
    
    # Update feature vector
    feature_vector = np.concatenate([
        # ... existing features ...,
        [tempo]
    ])
```

---

## Performance Optimization

### Feature Extraction
- **Caching**: Features saved as NPZ files
- **Parallel Processing**: Can process multiple files concurrently
- **Lazy Loading**: Features loaded on-demand during training

### Model Training
- **Random Forest**: Parallelizable (uses all CPU cores)
- **Stratified Splitting**: Preserves class distribution
- **Early Stopping**: Validation-based (if implemented)

### Memory Management
- **Streaming**: Audio loaded per-file (not all at once)
- **Feature Compression**: NPZ format is compressed
- **Garbage Collection**: Explicit cleanup in long-running scripts

---

## Error Handling

### Graceful Degradation
- Missing audio files: Skip with warning
- Invalid metadata: Use defaults where possible
- Feature extraction errors: Log and continue

### Validation
- Audio format validation (sample rate, channels)
- Metadata schema validation
- Feature dimension checking

---

## Testing Strategy

### Unit Tests (Recommended)
```python
# Test feature extraction
def test_feature_extraction():
    dataset = IsanInstrumentDataset()
    features, vector = dataset.extract_features("test.wav")
    assert len(vector) == 25

# Test metadata creation
def test_metadata_creation():
    dataset = IsanInstrumentDataset()
    metadata = dataset.create_metadata_entry(...)
    assert 'instrument' in metadata
    assert 'technique' in metadata
```

### Integration Tests
- End-to-end pipeline execution
- Model training with synthetic data
- Prediction accuracy verification

---

## Future Enhancements

### Potential Improvements
1. **Deep Learning**: CNN/RNN models for sequential patterns
2. **Transfer Learning**: Pre-trained audio models
3. **Real-time Processing**: Streaming feature extraction
4. **Multi-label**: Techniques can co-occur
5. **Uncertainty Quantification**: Confidence intervals
6. **Active Learning**: Query most informative samples
7. **Web API**: REST endpoint for predictions
8. **Visualization**: Interactive feature space exploration

### Architectural Changes
- **Microservices**: Separate services for extraction, training, inference
- **Database**: PostgreSQL for metadata (instead of JSON/CSV)
- **Message Queue**: Async processing with Celery/Redis
- **Containerization**: Docker for reproducibility
- **Cloud Storage**: S3/GCS for large audio files

---

## Dependencies

### Core Libraries
- **librosa**: Audio processing and feature extraction
- **numpy**: Numerical computing
- **pandas**: Data manipulation
- **scikit-learn**: Machine learning
- **matplotlib**: Visualization
- **soundfile**: Audio I/O

### Version Requirements
See `pyproject.toml` for exact versions.

---

## License & Attribution

- **Code**: Open source (specify license)
- **Audio Data**: Requires performer consent
- **Cultural Heritage**: Acknowledge Isan/Lao traditions
- **Research Use**: Educational and research purposes only
