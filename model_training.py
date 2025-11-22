
"""
Machine Learning Pipeline for Isan Instrument Technique Classification
Trains models to classify Phin and Khaen playing techniques
"""

import numpy as np
import pandas as pd
from pathlib import Path
from typing import Tuple, List, Dict
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import classification_report, confusion_matrix, f1_score
import json


class IsanTechniqueClassifier:
    """Classifier for Phin and Khaen playing techniques"""
    
    def __init__(self, dataset_path: str = "./dataset"):
        self.dataset_path = Path(dataset_path)
        self.label_encoder = LabelEncoder()
        self.scaler = StandardScaler()
        self.model = None
        self.feature_vectors = []
        self.labels = []
        self.metadata_list = []
    
    def load_dataset(self) -> Tuple[np.ndarray, np.ndarray, List[Dict]]:
        """Load all processed features and labels"""
        
        feature_dir = self.dataset_path / "processed_features"
        
        if not feature_dir.exists():
            raise FileNotFoundError(f"Feature directory not found: {feature_dir}")
        
        # Load all feature files
        for feature_file in feature_dir.glob("*_features.npz"):
            # Load numpy features
            data = np.load(feature_file)
            
            # Create feature vector from MFCCs and Chroma
            mfcc_mean = data.get('mfcc_mean', np.zeros(13))
            chroma_mean = data.get('chroma_mean', np.zeros(12))
            feature_vector = np.concatenate([mfcc_mean, chroma_mean])
            
            # Load metadata to get label
            metadata_file = feature_file.with_suffix('.features.json')
            if metadata_file.exists():
                with open(metadata_file, 'r') as f:
                    metadata = json.load(f)
                
                # Find corresponding full metadata
                stem = feature_file.stem.replace('_features', '')
                for instrument in ['phin', 'khaen']:
                    for technique_dir in (self.dataset_path / instrument).glob('*'):
                        full_metadata_path = technique_dir / f"{stem}_metadata.json"
                        if full_metadata_path.exists():
                            with open(full_metadata_path, 'r') as f:
                                full_metadata = json.load(f)
                            
                            # Create label from instrument + technique
                            label = f"{full_metadata['instrument']}_{full_metadata['technique']}"
                            
                            self.feature_vectors.append(feature_vector)
                            self.labels.append(label)
                            self.metadata_list.append(full_metadata)
                            break
        
        X = np.array(self.feature_vectors)
        y = np.array(self.labels)
        
        print(f"✓ Loaded {len(X)} samples")
        print(f"  Feature dimension: {X.shape[1]}")
        print(f"  Unique classes: {len(np.unique(y))}")
        
        return X, y, self.metadata_list
    
    def prepare_data(
        self,
        test_size: float = 0.15,
        val_size: float = 0.15,
        random_state: int = 42
    ) -> Tuple:
        """Split data into train/val/test sets"""
        
        X, y, _ = self.load_dataset()
        
        # Encode labels
        y_encoded = self.label_encoder.fit_transform(y)
        
        # First split: separate test set
        X_temp, X_test, y_temp, y_test = train_test_split(
            X, y_encoded, test_size=test_size, random_state=random_state, stratify=y_encoded
        )
        
        # Second split: separate validation from training
        val_ratio = val_size / (1 - test_size)
        X_train, X_val, y_train, y_val = train_test_split(
            X_temp, y_temp, test_size=val_ratio, random_state=random_state, stratify=y_temp
        )
        
        # Normalize features
        X_train = self.scaler.fit_transform(X_train)
        X_val = self.scaler.transform(X_val)
        X_test = self.scaler.transform(X_test)
        
        print(f"\n✓ Data split:")
        print(f"  Training: {len(X_train)} samples ({len(X_train)/(len(X))*100:.1f}%)")
        print(f"  Validation: {len(X_val)} samples ({len(X_val)/(len(X))*100:.1f}%)")
        print(f"  Test: {len(X_test)} samples ({len(X_test)/(len(X))*100:.1f}%)")
        
        return X_train, X_val, X_test, y_train, y_val, y_test
    
    def train_random_forest(
        self,
        X_train: np.ndarray,
        y_train: np.ndarray,
        n_estimators: int = 100,
        max_depth: int = 10
    ):
        """Train Random Forest classifier"""
        
        self.model = RandomForestClassifier(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=42,
            class_weight='balanced'  # Handle class imbalance
        )
        
        print("\nTraining Random Forest...")
        self.model.fit(X_train, y_train)
        print("✓ Training complete")
    
    def train_svm(self, X_train: np.ndarray, y_train: np.ndarray):
        """Train SVM classifier"""
        
        self.model = SVC(
            kernel='rbf',
            C=1.0,
            gamma='scale',
            class_weight='balanced',
            random_state=42
        )
        
        print("\nTraining SVM...")
        self.model.fit(X_train, y_train)
        print("✓ Training complete")
    
    def evaluate(
        self,
        X_test: np.ndarray,
        y_test: np.ndarray,
        set_name: str = "Test"
    ) -> Dict:
        """Evaluate model performance"""
        
        if self.model is None:
            raise ValueError("Model not trained yet")
        
        # Predictions
        y_pred = self.model.predict(X_test)
        
        # Calculate metrics
        accuracy = self.model.score(X_test, y_test)
        f1_macro = f1_score(y_test, y_pred, average='macro')
        f1_weighted = f1_score(y_test, y_pred, average='weighted')
        
        print(f"\n{set_name} Set Evaluation:")
        print(f"  Accuracy: {accuracy:.4f}")
        print(f"  F1-Score (Macro): {f1_macro:.4f}")
        print(f"  F1-Score (Weighted): {f1_weighted:.4f}")
        
        # Classification report
        class_names = self.label_encoder.classes_
        print(f"\nClassification Report ({set_name} Set):")
        print(classification_report(
            y_test,
            y_pred,
            target_names=class_names,
            zero_division=0
        ))
        
        # Confusion matrix
        cm = confusion_matrix(y_test, y_pred)
        
        return {
            'accuracy': accuracy,
            'f1_macro': f1_macro,
            'f1_weighted': f1_weighted,
            'confusion_matrix': cm.tolist(),
            'class_names': class_names.tolist()
        }
    
    def save_model(self, output_path: str = "./models"):
        """Save trained model and preprocessing objects"""
        import pickle
        
        output_dir = Path(output_path)
        output_dir.mkdir(exist_ok=True)
        
        # Save model
        with open(output_dir / "classifier.pkl", 'wb') as f:
            pickle.dump(self.model, f)
        
        # Save label encoder
        with open(output_dir / "label_encoder.pkl", 'wb') as f:
            pickle.dump(self.label_encoder, f)
        
        # Save scaler
        with open(output_dir / "scaler.pkl", 'wb') as f:
            pickle.dump(self.scaler, f)
        
        print(f"\n✓ Model saved to {output_dir}")
    
    def predict_technique(self, feature_vector: np.ndarray) -> Tuple[str, float]:
        """Predict playing technique from feature vector"""
        
        if self.model is None:
            raise ValueError("Model not trained yet")
        
        # Normalize
        feature_vector_scaled = self.scaler.transform(feature_vector.reshape(1, -1))
        
        # Predict
        prediction = self.model.predict(feature_vector_scaled)[0]
        technique = self.label_encoder.inverse_transform([prediction])[0]
        
        # Get probability if available
        if hasattr(self.model, 'predict_proba'):
            probabilities = self.model.predict_proba(feature_vector_scaled)[0]
            confidence = probabilities[prediction]
        else:
            confidence = 1.0  # SVM without probability
        
        return technique, confidence


def train_pipeline():
    """Complete training pipeline"""
    
    print("=" * 60)
    print("Isan Instrument Technique Classification Pipeline")
    print("=" * 60)
    
    # Initialize classifier
    classifier = IsanTechniqueClassifier("./dataset")
    
    # Prepare data
    try:
        X_train, X_val, X_test, y_train, y_val, y_test = classifier.prepare_data()
    except FileNotFoundError as e:
        print(f"\n⚠ Error: {e}")
        print("\nPlease ensure you have:")
        print("1. Created the dataset structure")
        print("2. Added audio recordings")
        print("3. Processed recordings with dataset_manager.py")
        return
    
    # Train Random Forest
    classifier.train_random_forest(X_train, y_train)
    
    # Evaluate on validation set
    val_metrics = classifier.evaluate(X_val, y_val, "Validation")
    
    # Evaluate on test set
    test_metrics = classifier.evaluate(X_test, y_test, "Test")
    
    # Save model
    classifier.save_model()
    
    # Save metrics
    metrics = {
        'validation': val_metrics,
        'test': test_metrics
    }
    
    with open("./models/metrics.json", 'w') as f:
        json.dump(metrics, f, indent=2)
    
    print("\n" + "=" * 60)
    print("Training Complete!")
    print("=" * 60)


if __name__ == "__main__":
    train_pipeline()
