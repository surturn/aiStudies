import matplotlib.pyplot as plt
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Load the dataset
mnist = fetch_openml('mnist_784', version=1,as_frame=False)
X, y = mnist.data, mnist.target

#Distinguish between digits 0-9
X_train, X_test, y_train, y_test = train_test_split(X[:5000],y[:5000],test_size=0.2)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

print(f"Accuracy: {model.score(X_test, y_test)*100:.2f}%")