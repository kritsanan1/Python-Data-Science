
# Contributing to Isan Traditional Music Dataset

Thank you for your interest in contributing! This project aims to preserve and analyze Isan traditional music through ethical AI research.

---

## Table of Contents
1. [Code of Conduct](#code-of-conduct)
2. [How to Contribute](#how-to-contribute)
3. [Contributing Recordings](#contributing-recordings)
4. [Contributing Code](#contributing-code)
5. [Ethical Guidelines](#ethical-guidelines)
6. [Development Setup](#development-setup)
7. [Testing](#testing)
8. [Documentation](#documentation)

---

## Code of Conduct

### Our Pledge
- **Respect**: Honor the cultural heritage of Isan and Lao traditions
- **Consent**: All recordings must have explicit performer consent
- **Attribution**: Credit performers and communities appropriately
- **Integrity**: Maintain data quality and ethical standards
- **Collaboration**: Work together with cultural experts and musicians

### Unacceptable Behavior
- Using recordings without consent
- Misrepresenting cultural context
- Commercial exploitation without permission
- Disrespecting performers or communities

---

## How to Contribute

### Types of Contributions Welcome

1. **Audio Recordings**
   - Field recordings of Phin and Khaen performances
   - Studio recordings with high quality
   - Diverse playing techniques and styles

2. **Code Improvements**
   - Bug fixes
   - Feature extraction enhancements
   - Model improvements
   - Performance optimizations

3. **Documentation**
   - Usage examples
   - Tutorials
   - Cultural context information
   - API documentation

4. **Cultural Expertise**
   - Technique descriptions
   - Regional variations
   - Performance context
   - Expert validation

---

## Contributing Recordings

### Requirements

**Mandatory:**
- ✅ **Explicit written consent** from performer(s)
- ✅ **High-quality audio** (44.1kHz or higher, WAV format)
- ✅ **Complete metadata** (performer, date, location, technique)
- ✅ **Cultural context** information

**Recommended:**
- Studio or field recording specifications
- Multiple takes/variations
- Different techniques demonstrated
- Regional style documentation

### Consent Form Template

```
RECORDING CONSENT FORM
Isan Traditional Music Dataset

Performer Name: ___________________________
Date: _____________________________________
Location: _________________________________

I grant permission for this recording to be:
☐ Used for AI research and education
☐ Shared in academic publications
☐ Included in open datasets (specify license: ______)

Credit Attribution: _________________________
Contact Information: _______________________

Signature: _________________ Date: _________
```

### Submission Process

1. **Prepare Files**
   ```
   submission/
   ├── consent_form_signed.pdf
   ├── recording1.wav
   ├── recording2.wav
   └── metadata.json
   ```

2. **Create Metadata**
   ```json
   {
     "performer": "Full Name",
     "instrument": "phin",
     "technique": "fast_plucking",
     "recording_date": "2025-11-20",
     "location": "Sakon Nakhon, Thailand",
     "cultural_context": "Traditional Lam Vang",
     "consent_obtained": true,
     "license": "CC BY-NC 4.0"
   }
   ```

3. **Submit via GitHub**
   - Fork the repository
   - Add files to `contributed_recordings/`
   - Create pull request with description

4. **Review Process**
   - Ethical compliance check
   - Audio quality verification
   - Metadata completeness
   - Cultural accuracy review

---

## Contributing Code

### Development Workflow

1. **Fork & Clone**
   ```bash
   git clone https://github.com/your-username/isan-music-dataset.git
   cd isan-music-dataset
   ```

2. **Create Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make Changes**
   - Follow code style guidelines
   - Add tests for new features
   - Update documentation

4. **Test**
   ```bash
   # Run all tests
   python -m pytest tests/
   
   # Test specific module
   python -m pytest tests/test_dataset_manager.py
   ```

5. **Commit**
   ```bash
   git add .
   git commit -m "feat: add new feature extraction method"
   ```

6. **Push & PR**
   ```bash
   git push origin feature/your-feature-name
   ```
   Then create a pull request on GitHub.

### Code Style

**Python:**
- Follow PEP 8
- Use type hints where possible
- Maximum line length: 100 characters
- Docstrings for all public methods

**Example:**
```python
def extract_custom_feature(
    audio_path: str,
    sample_rate: int = 44100
) -> dict:
    """
    Extract custom audio feature.
    
    Args:
        audio_path: Path to audio file
        sample_rate: Target sample rate in Hz
    
    Returns:
        Dictionary with extracted features
    
    Raises:
        FileNotFoundError: If audio file doesn't exist
    """
    # Implementation
    pass
```

### Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add tempo extraction feature
fix: correct MFCC calculation for edge cases
docs: update API reference with examples
test: add unit tests for feature extraction
refactor: simplify metadata validation logic
```

---

## Ethical Guidelines

### Recording Ethics

1. **Informed Consent**
   - Explain project purpose clearly
   - Describe how recordings will be used
   - Provide opt-out options
   - Document consent in writing

2. **Fair Compensation**
   - Compensate performers appropriately
   - Consider cultural norms
   - Acknowledge contributions publicly

3. **Cultural Respect**
   - Consult cultural experts
   - Preserve context and meaning
   - Avoid misappropriation
   - Credit communities appropriately

4. **Privacy Protection**
   - Anonymize data if requested
   - Protect performer identities
   - Secure storage of sensitive information

### Data Usage Ethics

1. **Non-Commercial Default**
   - Research and education only (unless specified)
   - Commercial use requires explicit permission
   - Share benefits with communities

2. **Attribution Requirements**
   - Always credit performers
   - Acknowledge cultural origins
   - Link to source communities

3. **Bias Mitigation**
   - Include diverse regional styles
   - Balance instrument representation
   - Avoid stereotyping

---

## Development Setup

### Local Environment

```bash
# Clone repository
git clone https://github.com/username/isan-music-dataset.git
cd isan-music-dataset

# Dependencies are managed by Replit
# Or install manually:
pip install -r requirements.txt

# Initialize dataset
python -c "from dataset_manager import IsanInstrumentDataset; IsanInstrumentDataset('./dataset')"
```

### Generate Test Data

```bash
python generate_test_data.py
```

### Run Pipeline

```bash
python run_pipeline.py --skip-extract
```

---

## Testing

### Unit Tests

Create tests in `tests/` directory:

```python
# tests/test_dataset_manager.py
import pytest
from dataset_manager import IsanInstrumentDataset

def test_metadata_creation():
    dataset = IsanInstrumentDataset()
    metadata = dataset.create_metadata_entry(
        instrument="phin",
        technique="vibrato",
        performer="Test Performer",
        recording_date="2025-11-22",
        location="Test Location",
        key="Test Key",
        tempo="♩=80",
        cultural_context="Test Context"
    )
    
    assert metadata['instrument'] == 'phin'
    assert metadata['technique'] == 'vibrato'
    assert 'consent_obtained' in metadata

def test_feature_extraction():
    dataset = IsanInstrumentDataset()
    # Assumes test.wav exists
    features, vector = dataset.extract_features("test_audio/phin_vibrato_1.wav")
    
    assert len(vector) == 25
    assert 'mfcc' in features
    assert 'chroma' in features
```

### Run Tests

```bash
python -m pytest tests/ -v
```

---

## Documentation

### Documentation Standards

1. **Code Documentation**
   - Docstrings for all public APIs
   - Inline comments for complex logic
   - Type hints for function signatures

2. **User Documentation**
   - Clear usage examples
   - Step-by-step guides
   - Troubleshooting sections

3. **Cultural Documentation**
   - Technique descriptions
   - Historical context
   - Regional variations

### Building Documentation

```bash
# Update docs/ directory
# Rebuild README if needed
```

---

## Pull Request Process

1. **Before Submitting**
   - [ ] Code follows style guidelines
   - [ ] Tests added and passing
   - [ ] Documentation updated
   - [ ] Ethical guidelines followed

2. **PR Description Template**
   ```markdown
   ## Description
   Brief description of changes
   
   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Documentation
   - [ ] Audio recordings
   
   ## Testing
   How has this been tested?
   
   ## Ethical Compliance
   - [ ] Consent obtained (if audio)
   - [ ] Cultural respect maintained
   - [ ] Attribution complete
   
   ## Checklist
   - [ ] Code follows style guide
   - [ ] Tests pass
   - [ ] Documentation updated
   ```

3. **Review Process**
   - Maintainers review code/recordings
   - Ethical compliance verified
   - Cultural accuracy checked
   - Feedback provided
   - Approved and merged

---

## Getting Help

- **Questions**: Open a GitHub issue
- **Cultural Guidance**: Consult with listed cultural advisors
- **Technical Help**: Check documentation first, then ask

---

## Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Credited in academic publications
- Acknowledged in dataset releases

---

## License

By contributing, you agree that your contributions will be licensed under the same license as the project (specify license in LICENSE file).

---

**Thank you for helping preserve and analyze Isan traditional music! 🎵**
