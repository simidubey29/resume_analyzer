from sklearn.linear_model import LogisticRegression

# dummy training data
X = [
    [0.2, 0.4, 0.3],
    [0.6, 0.7, 0.8],
    [0.8, 0.9, 0.9]
]
y = [0, 1, 1]

model = LogisticRegression()
model.fit(X, y)

def predict_shortlisting(features):
    prob = model.predict_proba([features])[0][1]
    return round(prob * 100, 2)
