from sklearn.datasets import load_iris
import pandas as pd

iris = load_iris()

df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['species'] = iris.target


print(df.head())
print(df['species'].value_counts())

from sklearn.model_selection import train_test_split

X = df.drop('species', axis=1)   # sirf features (measurements)
y = df['species']                 # sirf labels (answer)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Training samples:", X_train.shape[0])
print("Testing samples:", X_test.shape[0])


from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# Model banana, K=3 rakhte hain
model = KNeighborsClassifier(n_neighbors=3)

# Model ko training data se sikhana
model.fit(X_train, y_train)

# Testing data pe predict karna
y_pred = model.predict(X_test)

# Accuracy check karna - model kitna sahi tha
accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", accuracy)