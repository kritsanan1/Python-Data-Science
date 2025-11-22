
# API Reference

## IsanInstrumentDataset

The main class for managing the Isan Traditional Music Dataset.

### Constructor

```python
IsanInstrumentDataset(base_path: str = "./dataset")
```

**Parameters:**
- `base_path` (str): Root directory for the dataset. Default: `"./dataset"`

**Example:**
```python
from dataset_manager import IsanInstrumentDataset

dataset = IsanInstrumentDataset("./dataset")
```

---

### Methods

#### `create_metadata_entry()`

Create a metadata dictionary for a recording.

```python
create_metadata_entry(
    instrument: str,
    technique: str,
    performer: str,
    recording_date: str,
    location: str,
    key: str,
    tempo: str,
    cultural_context: str,
    additional_info: dict = None
) -> dict
```

**Parameters:**
- `instrument` (str): "phin" or "khaen"
- `technique` (str): Playing technique (e.g., "fast_plucking", "drone")
- `performer` (str): Name of the performer
- `recording_date` (str): Date in YYYY-MM-DD format
- `location` (str): Recording location
- `key` (str): Musical key/scale
- `tempo` (str): Tempo marking (e.g., "♩=80")
- `cultural_context` (str): Cultural background (e.g., "Lam Vang folk song")
- `additional_info` (dict, optional): Extra metadata fields

**Returns:**
- `dict`: Complete metadata dictionary

**Example:**
```python
metadata = dataset.create_metadata_entry(
    instrument="phin",
    technique="fast_plucking",
    performer="Master Somchai",
    recording_date="2025-11-20",
    location="Sakon Nakhon",
    key="Isan pentatonic",
    tempo="♩=80",
    cultural_context="Traditional folk song",
    additional_info={"microphone": "Neumann U87"}
)
```

---

#### `process_recording()`

Process an audio file and extract features.

```python
process_recording(
    audio_path: str,
    metadata: dict,
    save_features: bool = True
) -> tuple[dict, np.ndarray]
```

**Parameters:**
- `audio_path` (str): Path to audio file (.wav)
- `metadata` (dict): Metadata dictionary from `create_metadata_entry()`
- `save_features` (bool): Whether to save features to disk. Default: `True`

**Returns:**
- `tuple`: (features_dict, feature_vector)
  - `features_dict` (dict): Detailed feature breakdown
  - `feature_vector` (np.ndarray): Flattened feature array (25-dim)

**Example:**
```python
features, vector = dataset.process_recording(
    audio_path="recording.wav",
    metadata=metadata,
    save_features=True
)
```

---

#### `extract_features()`

Extract audio features from a file.

```python
extract_features(audio_path: str) -> tuple[dict, np.ndarray]
```

**Parameters:**
- `audio_path` (str): Path to audio file

**Returns:**
- `tuple`: (features_dict, feature_vector)

**Extracted Features:**
- **MFCCs**: 13 coefficients (mean)
- **Chroma**: 12 pitch classes (mean)
- **Spectral Centroid**: Mean frequency center
- **Spectral Rolloff**: Frequency below which 85% of energy is contained
- **Zero Crossing Rate**: Rate of signal sign changes
- **RMS Energy**: Root mean square energy

---

#### `create_training_manifest()`

Generate CSV manifest of all processed recordings.

```python
create_training_manifest() -> pd.DataFrame
```

**Returns:**
- `pd.DataFrame`: Manifest with columns:
  - `audio_path`: Path to audio file
  - `feature_path`: Path to feature file
  - `instrument`: "phin" or "khaen"
  - `technique`: Playing technique
  - `performer`: Performer name
  - `duration`: Audio duration (seconds)

**Example:**
```python
manifest = dataset.create_training_manifest()
print(f"Total recordings: {len(manifest)}")
```

---

## TechniqueClassifier

ML model for technique classification.

### Constructor

```python
TechniqueClassifier(dataset_path: str = "./dataset")
```

**Parameters:**
- `dataset_path` (str): Path to dataset directory

---

### Methods

#### `load_dataset()`

Load processed features and labels.

```python
load_dataset() -> tuple[np.ndarray, np.ndarray, list]
```

**Returns:**
- `tuple`: (X, y, file_paths)
  - `X` (np.ndarray): Feature matrix (n_samples × 25)
  - `y` (np.ndarray): Label array
  - `file_paths` (list): Audio file paths

---

#### `prepare_data()`

Split data into train/validation/test sets.

```python
prepare_data() -> tuple
```

**Returns:**
- `tuple`: (X_train, X_val, X_test, y_train, y_val, y_test)

**Split Ratios:**
- Training: 70%
- Validation: 15%
- Test: 15%

---

#### `train()`

Train the Random Forest classifier.

```python
train(
    X_train: np.ndarray,
    y_train: np.ndarray,
    X_val: np.ndarray,
    y_val: np.ndarray
) -> dict
```

**Parameters:**
- `X_train`: Training features
- `y_train`: Training labels
- `X_val`: Validation features
- `y_val`: Validation labels

**Returns:**
- `dict`: Training metrics (accuracy, F1-score)

---

#### `evaluate()`

Evaluate model on test set.

```python
evaluate(X_test: np.ndarray, y_test: np.ndarray) -> dict
```

**Returns:**
- `dict`: Evaluation metrics and confusion matrix

---

#### `save_model()`

Save trained model to disk.

```python
save_model(path: str = "models/technique_classifier.pkl")
```

---

#### `load_model()`

Load trained model from disk.

```python
load_model(path: str = "models/technique_classifier.pkl")
```

---

## Utility Functions

### `train_pipeline()`

Complete training pipeline from data loading to evaluation.

```python
from model_training import train_pipeline

train_pipeline()
```

**Outputs:**
- Trained model saved to `models/technique_classifier.pkl`
- Evaluation report printed to console
- Confusion matrix visualization

---

## Feature Vector Structure

The 25-dimensional feature vector:

```
[MFCC_0, MFCC_1, ..., MFCC_12,      # 13 coefficients
 Chroma_0, Chroma_1, ..., Chroma_11, # 12 pitch classes
 Spectral_Centroid,                  # 1 value
 Spectral_Rolloff,                   # 1 value
 Zero_Crossing_Rate,                 # 1 value
 RMS_Energy]                         # 1 value
```

**Total: 25 features**
