
# Dataset Statistics

## Current Status

**Last Updated**: 2025-11-22

### Overview
```
Total Recordings: 29 (projected)
├── Synthetic Test Data: 24
│   ├── Phin: 12 samples
│   │   ├── Fast Plucking: 3
│   │   ├── Legato: 3
│   │   ├── Vibrato: 3
│   │   └── Harmonic Plucking: 3
│   └── Khaen: 12 samples
│       ├── Single Note: 3
│       ├── Harmonic Overblow: 3
│       ├── Drone: 3
│       └── Melodic Phrase: 3
└── Real Recordings: 5
    ├── Phuthai (Khaen): 4
    └── Toei: 1
```

---

## Instrument Distribution

| Instrument | Recordings | Percentage |
|------------|------------|------------|
| Phin       | 12         | 41.4%      |
| Khaen      | 17         | 58.6%      |
| **Total**  | **29**     | **100%**   |

---

## Technique Distribution

### Phin Techniques

| Technique           | Samples | Duration (avg) |
|---------------------|---------|----------------|
| Fast Plucking       | 3       | ~3 sec         |
| Legato              | 3       | ~3 sec         |
| Vibrato             | 3       | ~3 sec         |
| Harmonic Plucking   | 3       | ~3 sec         |

### Khaen Techniques

| Technique           | Samples | Duration (avg) |
|---------------------|---------|----------------|
| Single Note         | 3       | ~3 sec         |
| Harmonic Overblow   | 3       | ~3 sec         |
| Drone               | 3       | ~3 sec         |
| Melodic Phrase      | 3       | ~3 sec         |
| Real Recordings     | 5       | Varies         |

---

## Audio Specifications

### Synthetic Test Data
- **Sample Rate**: 22,050 Hz
- **Bit Depth**: 16-bit (float32 converted to int16)
- **Format**: WAV
- **Channels**: Mono
- **Duration**: ~3 seconds each
- **Total Duration**: ~72 seconds (24 samples)

### Real Recordings
- **Sample Rate**: Varies (likely 44.1kHz or 48kHz)
- **Format**: WAV
- **Source**: Field/studio recordings from ethnic groups
- **Ethnic Groups Represented**:
  - Phuthai (4 recordings - all Khaen)
  - Toei (1 recording)

---

## Feature Statistics

### Feature Dimensions
- **Total Features**: 25 per recording
  - MFCCs: 13
  - Chroma: 12
  - Spectral Centroid: 1
  - Spectral Rolloff: 1
  - Zero Crossing Rate: 1
  - RMS Energy: 1

### Feature Ranges (Synthetic Data)

| Feature              | Min    | Max     | Mean   | Std Dev |
|----------------------|--------|---------|--------|---------|
| MFCC-1               | -400   | 400     | 0      | ~50     |
| Spectral Centroid    | 500    | 4000    | ~2000  | ~800    |
| Spectral Rolloff     | 1000   | 8000    | ~4000  | ~1500   |
| Zero Crossing Rate   | 0.01   | 0.3     | ~0.15  | ~0.08   |
| RMS Energy           | 0.01   | 0.5     | ~0.1   | ~0.05   |

*Note: Values are approximate for synthetic data*

---

## Data Splits (Recommended)

For model training with 29 samples:

| Split      | Percentage | Samples | Purpose           |
|------------|------------|---------|-------------------|
| Training   | 70%        | 20      | Model training    |
| Validation | 15%        | 4       | Hyperparameter    |
| Test       | 15%        | 5       | Final evaluation  |

---

## Regional Distribution

### Real Recordings
| Region/Ethnic Group | Recordings | Instrument |
|---------------------|------------|------------|
| Phuthai             | 4          | Khaen      |
| Toei                | 1          | TBD        |

*More regional diversity needed for robust model*

---

## Data Quality Metrics

### Synthetic Data
- **Quality**: High (programmatically generated)
- **Consistency**: Uniform duration and format
- **Diversity**: Limited (8 technique types × 3 samples)
- **Realism**: Low (synthetic approximations)

### Real Recordings
- **Quality**: Variable (field/studio)
- **Consistency**: Inconsistent duration/format
- **Diversity**: Limited ethnic group representation
- **Authenticity**: High (actual performances)

---

## Model Performance (Expected)

With current 29 samples:

| Metric           | Expected Range | Notes                        |
|------------------|----------------|------------------------------|
| Training Acc     | 70-85%         | Small dataset, may overfit   |
| Validation Acc   | 60-75%         | High variance expected       |
| Test Acc         | 55-70%         | Limited generalization       |
| F1-Score         | 0.55-0.70      | Class imbalance              |

**Recommendation**: Collect 100+ real recordings for production use

---

## Data Collection Progress

### Target Goals

| Category              | Current | Target | Progress |
|-----------------------|---------|--------|----------|
| Total Recordings      | 29      | 200+   | 14.5%    |
| Phin Recordings       | 12      | 100    | 12%      |
| Khaen Recordings      | 17      | 100    | 17%      |
| Regional Diversity    | 2       | 10+    | 20%      |
| Professional Perf.    | 0       | 50+    | 0%       |

### Priority Needs
1. ✅ **More real recordings** (currently 5, need 50+)
2. ✅ **Regional diversity** (currently 2 groups, need 10+)
3. ✅ **Professional performers** (currently 0)
4. ✅ **Longer recordings** (>10 seconds)
5. ✅ **Studio quality** recordings

---

## Data Augmentation Opportunities

To expand the dataset artificially:

### Audio Augmentation
- Time stretching (±10%)
- Pitch shifting (±2 semitones)
- Adding background noise
- Speed perturbation
- Reverb simulation

**Potential Expansion**: 29 → 150+ samples with augmentation

---

## Ethical Compliance Status

### Consent Documentation
- **Synthetic Data**: N/A (generated)
- **Real Recordings**: ⚠️ **Needs verification**
  - Check if consent forms exist
  - Verify performer attribution
  - Confirm usage rights

### Cultural Attribution
- **Documented Origins**: 2 ethnic groups (Phuthai, Toei)
- **Context Provided**: Limited
- **Expert Validation**: ⚠️ **Needed**

---

## Next Steps for Data Collection

1. **Immediate** (1-2 weeks)
   - Process remaining test audio (24 files)
   - Verify consent for real recordings
   - Document metadata for all files

2. **Short-term** (1-3 months)
   - Collect 20+ professional recordings
   - Add 3-5 more regional variations
   - Establish partnership with musicians

3. **Long-term** (3-12 months)
   - Reach 100+ recordings per instrument
   - Comprehensive regional coverage
   - Multi-performer per technique

---

## Dataset Growth Tracking

### Timeline

```
Nov 2025:    29 samples (baseline)
Dec 2025:    50+ samples (target)
Jan 2026:    75+ samples
Mar 2026:    100+ samples
Jun 2026:    150+ samples
Dec 2026:    200+ samples (production-ready)
```

---

## Usage Statistics

### Downloads (if public)
- Not yet publicly released

### Research Usage
- Internal development and testing

### Citations
- Dataset not yet published

---

## Version History

| Version | Date       | Samples | Changes                    |
|---------|------------|---------|----------------------------|
| 0.1     | 2025-11-22 | 29      | Initial dataset creation   |
| 0.2     | TBD        | 50+     | Added real recordings      |

---

**For questions or to contribute data, see [CONTRIBUTING.md](CONTRIBUTING.md)**
