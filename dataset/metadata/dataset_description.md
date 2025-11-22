# Isan Traditional Music Dataset
## Phin (Isan Lute) and Khaen (Isan Mouth Organ) Playing Style Recognition

### Dataset Overview
This dataset contains audio recordings and annotations for training AI models to recognize and analyze 
the playing styles of two traditional Isan instruments: Phin and Khaen.

### Ethical Compliance
- ✓ All recordings obtained with explicit informed consent
- ✓ Performers and communities credited in metadata
- ✓ Cultural origins documented and respected
- ✓ Data used for research and cultural preservation purposes only

### Dataset Structure
```
/dataset
├── /phin
│   ├── /fast_plucking      # Rapid plucking technique
│   ├── /legato             # Smooth, connected notes
│   ├── /vibrato            # Pitch modulation
│   └── /harmonic_plucking  # Harmonic overtones
├── /khaen
│   ├── /single_note        # Individual note playing
│   ├── /harmonic_overblow  # Harmonic overtone technique
│   ├── /drone              # Sustained notes
│   └── /melodic_phrase     # Melodic sequences
├── /processed_features     # Extracted acoustic features (.npz, .json)
├── /annotations            # Transcriptions and detailed annotations
└── /metadata               # Dataset-level documentation
```

### Audio Specifications
- **Sample Rate**: 44.1 kHz
- **Bit Depth**: 24-bit
- **Format**: WAV (uncompressed)
- **Recording Contexts**: Solo performances and ensemble settings

### Feature Extraction
Each audio file is processed to extract:
- **MFCCs** (13 coefficients): Timbral characteristics
- **Chroma Features**: Pitch class distribution
- **Spectral Features**: Centroid, rolloff, bandwidth
- **Temporal Features**: Zero-crossing rate, RMS energy
- **Onset Detection**: Plucking patterns (Phin) and breath dynamics (Khaen)
- **Pitch Tracking**: Melodic contour analysis
- **Tempo**: Beat tracking

### Metadata Schema
Each recording includes:
- Instrument type (phin/khaen)
- Playing technique
- Performer name and credentials
- Recording date and location
- Musical key (e.g., Isan pentatonic scale)
- Tempo marking
- Cultural context (e.g., folk song, ritual music)
- Consent and licensing information

### Data Splits
- **Training**: 70%
- **Validation**: 15%
- **Test**: 15%

### Evaluation Metrics
- Technique classification accuracy
- F1-score (especially for rare techniques)
- Cross-cultural generalization
- Expert validation feedback

### Cultural Context
This dataset represents the musical traditions of:
- Northeastern Thailand (Isan region)
- Lao PDR
- Regional variations within Isan provinces

### Citation
When using this dataset, please:
1. Credit the performers and communities
2. Acknowledge the cultural heritage
3. Use responsibly for research and education

### Version Control
- Dataset versioning managed with DVC
- Changes tracked in CHANGELOG.md
- Reproducibility ensured through comprehensive documentation

### Contact & Contributions
For questions, corrections, or to contribute recordings:
- Ensure all ethical guidelines are followed
- Provide complete metadata
- Obtain proper consent documentation

---
*Dataset created for AI research in traditional music analysis*
*Respecting cultural heritage and intellectual property rights*
