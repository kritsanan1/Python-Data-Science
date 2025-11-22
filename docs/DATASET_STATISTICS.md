
# Dataset Statistics

## Current Status

**Last Updated**: 2025-11-22 (Updated with Real Data)

### Overview
```
Total Recordings: 10 (ACTUAL)
├── Synthetic Test Data: 5 entries (3 unique WAVs, 2 reused)
│   └── Khaen: 5 entries
│       └── Single Note: 5 (for pipeline testing)
└── Real Recordings: 5 ✅
    ├── Phuthai (Khaen Melodic Phrase): 4
    └── Toei (Khaen Melodic Phrase): 1
```

---

## Instrument Distribution

| Instrument | Recordings | Percentage |
|------------|------------|------------|
| Khaen      | 10 entries (8 unique) | 100%       |
| Phin       | 0          | 0%         |
| **Total**  | **10 entries (8 unique)** | **100%** |

---

## Technique Distribution

### Phin Techniques

| Technique           | Samples | Status          |
|---------------------|---------|-----------------|
| Fast Plucking       | 0       | Pending         |
| Legato              | 0       | Pending         |
| Vibrato             | 0       | Pending         |
| Harmonic Plucking   | 0       | Pending         |

### Khaen Techniques

| Technique           | Samples | Duration (avg)   | Type        |
|---------------------|---------|------------------|-------------|
| Single Note         | 5 entries (3 unique) | ~3 sec | Synthetic (test) |
| Melodic Phrase      | 5       | 74-164 sec       | Real (Authentic) |
| **Total**           | **10 entries (8 unique)** | **Varies** |             |

---

## Audio Specifications

### Synthetic Test Data
- **Sample Rate**: 22,050 Hz
- **Bit Depth**: 16-bit (float32 converted to int16)
- **Format**: WAV
- **Channels**: Mono
- **Duration**: ~3 seconds each
- **Total Duration**: ~9 seconds (3 unique WAVs, reused for 5 manifest entries for pipeline testing)

### Real Recordings (Authentic Field Recordings)
- **Sample Rate**: 22,050 Hz (original recordings)
- **Bit Depth**: 16-bit PCM
- **Format**: WAV (mono)
- **Source**: Authentic field recordings from ethnic groups
- **Duration**: 74-164 seconds (substantial recordings)
- **Ethnic Groups Represented**:
  - Phuthai (4 recordings - all Khaen Melodic Phrase)
  - Toei (1 recording - Khaen Melodic Phrase)
- **Cultural Significance**: Traditional Isan/Lao music from authentic performers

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

For model training with 10 samples:

| Split      | Percentage | Samples | Purpose           |
|------------|------------|---------|-------------------|
| Training   | 70%        | 7       | Model training    |
| Validation | 15%        | 1-2     | Hyperparameter    |
| Test       | 15%        | 1-2     | Final evaluation  |

---

## Regional Distribution

### Real Recordings
| Region/Ethnic Group | Recordings | Instrument |
|---------------------|------------|------------|
| Phuthai             | 4          | Khaen      |
| Toei                | 1          | Khaen      |

*More regional diversity needed for robust model*

---

## Data Quality Metrics

### Synthetic Data
- **Quality**: High (programmatically generated)
- **Consistency**: Uniform duration and format
- **Diversity**: Very limited (1 technique type, 3 unique WAVs reused as 5 entries)
- **Realism**: Low (synthetic approximations for pipeline testing only)

### Real Recordings
- **Quality**: Variable (field/studio)
- **Consistency**: Inconsistent duration/format
- **Diversity**: Limited ethnic group representation
- **Authenticity**: High (actual performances)

---

## Model Performance (Expected)

With current 10 samples:

| Metric           | Expected Range | Notes                        |
|------------------|----------------|------------------------------|
| Training Acc     | 60-80%         | Very small dataset, will overfit |
| Validation Acc   | 50-70%         | High variance expected       |
| Test Acc         | 50-65%         | Very limited generalization  |
| F1-Score         | 0.50-0.65      | Small sample size            |

**Recommendation**: Collect 100+ real recordings for production use

---

## Data Collection Progress

### Target Goals

| Category              | Current | Target | Progress |
|-----------------------|---------|--------|----------|
| Total Recordings      | 10      | 200+   | 5.0%     |
| Phin Recordings       | 0       | 100    | 0%       |
| Khaen Recordings      | 10      | 100    | 10%      |
| Real Recordings       | 5       | 100+   | 5%       |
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

**Potential Expansion**: 10 → 50+ samples with augmentation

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
Nov 2025:    10 samples (5 real + 5 synthetic)
Dec 2025:    30+ samples (target)
Jan 2026:    50+ samples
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
| 0.1     | 2025-11-22 | 10      | Initial dataset creation with 5 real recordings from Phuthai and Toei ethnic groups |
| 0.2     | TBD        | 30+     | Expand real recordings     |

---

**For questions or to contribute data, see [CONTRIBUTING.md](CONTRIBUTING.md)**
