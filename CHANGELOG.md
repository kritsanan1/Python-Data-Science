
# Changelog

All notable changes to the Isan Traditional Music Dataset will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Planned
- Real recording batch processing
- Model training with full dataset
- Deep learning model exploration
- Web API for predictions
- Interactive visualization dashboard

---

## [0.1.0] - 2025-11-22

### Added
- **Dataset Infrastructure**
  - Automatic directory structure creation
  - Metadata schema with ethical compliance fields
  - Feature extraction pipeline (25-dimensional features)
  - Training manifest generation (CSV format)

- **Feature Extraction**
  - MFCCs (13 coefficients)
  - Chroma features (12 pitch classes)
  - Spectral features (centroid, rolloff)
  - Temporal features (zero-crossing rate, RMS energy)
  - NPZ feature persistence

- **Model Training**
  - Random Forest classifier implementation
  - Stratified train/val/test split (70/15/15)
  - Evaluation metrics (accuracy, F1, confusion matrix)
  - Model persistence (pickle format)

- **Scripts and Tools**
  - `dataset_manager.py`: Core dataset management
  - `model_training.py`: ML training pipeline
  - `generate_test_data.py`: Synthetic audio generation
  - `process_real_recordings.py`: Batch processing for real audio
  - `run_pipeline.py`: End-to-end automation
  - `main.py`: Demo and visualization

- **Documentation**
  - README.md with project overview
  - Dataset description (Markdown)
  - API reference
  - Usage guide
  - Architecture documentation
  - Contributing guidelines
  - Dataset statistics

- **Test Data**
  - 24 synthetic audio samples
    - 12 Phin samples (4 techniques × 3 samples)
    - 12 Khaen samples (4 techniques × 3 samples)
  - ~3 seconds duration each
  - 22.05kHz sample rate

- **Real Recordings**
  - 5 field recordings from ethnic groups
    - 4 from Phuthai (Khaen)
    - 1 from Toei
  - Processed and feature-extracted

### Instruments Supported
- **Phin** (พิณ): 3-stringed Isan lute
  - Fast Plucking
  - Legato
  - Vibrato
  - Harmonic Plucking

- **Khaen** (แคน): Bamboo mouth organ
  - Single Note
  - Harmonic Overblow
  - Drone
  - Melodic Phrase

### Technical Specifications
- Audio format: WAV (44.1kHz recommended, 24-bit)
- Feature dimension: 25
- ML algorithm: Random Forest (100 trees, max depth 20)
- Storage: NPZ (features), JSON (metadata), CSV (manifest)

### Ethical Features
- Explicit consent tracking in metadata
- Cultural attribution requirements
- Research-use-only default license
- Performer credit system
- Privacy protection options

---

## [0.0.1] - 2025-11-15

### Added
- Initial project structure
- Basic dataset schema design
- Preliminary feature extraction exploration

---

## Versioning Scheme

- **Major version** (X.0.0): Breaking changes to data format or API
- **Minor version** (0.X.0): New features, instruments, or techniques
- **Patch version** (0.0.X): Bug fixes, documentation updates

---

## Version Milestones

### Version 0.2.0 (Target: December 2025)
- [ ] 50+ real recordings processed
- [ ] Model trained on real data
- [ ] Improved feature extraction
- [ ] Confidence scoring for predictions
- [ ] Cross-validation evaluation

### Version 0.5.0 (Target: March 2026)
- [ ] 100+ recordings per instrument
- [ ] Regional variation analysis
- [ ] Deep learning model baseline
- [ ] Web API deployment
- [ ] Public dataset release (with consent)

### Version 1.0.0 (Target: June 2026)
- [ ] 200+ high-quality recordings
- [ ] Production-ready model (>90% accuracy)
- [ ] Comprehensive regional coverage
- [ ] Expert validation completed
- [ ] Published research paper
- [ ] Community partnerships established

---

## Migration Guides

### Migrating from 0.0.1 to 0.1.0

**Breaking Changes:**
- Metadata schema updated with additional fields
- Feature vector dimension changed from unspecified to 25

**Steps:**
1. Re-process all audio files with new feature extraction
2. Update metadata to include consent and attribution
3. Regenerate training manifest

---

## Contributors

### Core Team
- Dataset Architecture & Implementation
- Feature Engineering
- Model Development

### Cultural Advisors
- (To be added: Traditional music experts)

### Data Contributors
- (To be added: Performers and recording contributors)

---

## Citation

```bibtex
@dataset{isan_music_2025,
  title={Isan Traditional Music Dataset: Phin and Khaen Playing Style Recognition},
  author={[Your Name/Team]},
  year={2025},
  version={0.1.0},
  url={https://github.com/your-repo/isan-music-dataset}
}
```

---

## Links

- **Repository**: https://github.com/your-repo/isan-music-dataset
- **Documentation**: See `docs/` directory
- **Issues**: https://github.com/your-repo/isan-music-dataset/issues
- **Discussions**: https://github.com/your-repo/isan-music-dataset/discussions

---

**Last Updated**: 2025-11-22
