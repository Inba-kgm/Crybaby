# train_model.py
import os
import numpy as np
import librosa
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

DATA_DIR = "data"  # parent folder with subfolders = labels

def extract_features(file_path):
    """Extract MFCC features from audio file."""
    y, sr = librosa.load(file_path, sr=None)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=20)
    return np.mean(mfcc.T, axis=0)  # average over time

def trains(DATA_DIR, extract_features):
    X, y = [], []
    for label in os.listdir(DATA_DIR):
        label_path = os.path.join(DATA_DIR, label)
        if os.path.isdir(label_path):
            for file in os.listdir(label_path):
                if file.endswith(".wav"):  # adjust for your dataset format
                    fpath = os.path.join(label_path, file)
                    features = extract_features(fpath)
                    X.append(features)
                    y.append(label)

    X, y = np.array(X), np.array(y)


    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)


    preds = model.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, preds))


    joblib.dump(model, "cry_model.pkl")
    print("Model saved as cry_model.pkl")
    return None

