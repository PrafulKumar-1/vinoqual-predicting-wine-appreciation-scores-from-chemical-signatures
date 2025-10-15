import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Generate synthetic wine quality data
data = {
    'fixed_acidity': np.random.rand(100),
    'volatile_acidity': np.random.rand(100),
    'citric_acid': np.random.rand(100),
    'residual_sugar': np.random.rand(100),
    'chlorides': np.random.rand(100),
    'free_sulfur_dioxide': np.random.rand(100),
    'total_sulfur_dioxide': np.random.rand(100),
    'density': np.random.rand(100),
    'pH': np.random.rand(100),
    'sulphates': np.random.rand(100),
    'alcohol': np.random.rand(100),
    'quality': np.random.randint(3, 9, 100)  # Wine quality scores (3-8)
}

df = pd.DataFrame(data)

# Define features (X) and target (y)
X = df.drop('quality', axis=1)
y = df['quality']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create a Random Forest Classifier model
model = RandomForestClassifier(n_estimators=100, random_state=42)

# Train the model
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy}")

# Print classification report
print(classification_report(y_test, y_pred))