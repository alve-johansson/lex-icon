from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

DATA = Path(__file__).parent
apartments = pd.read_csv(DATA / "apartments.csv")
churn = pd.read_csv(DATA / "churn.csv")

# Prepare the apartments. y is price_kr. X is all the other columns. district is text, so turn it into
# numbers with pd.get_dummies(..., dtype=int). Print X.columns.

""" X = pd.get_dummies(apartments, columns=['district'], dtype=int)
y = X.pop('price_kr')
print(X.columns) """
# print(X.head())

# Split into training and test data: test_size=0.2, random_state=42. Print how many rows each part
# has.
# Expected: 320 and 80.

""" X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42) """

### Exercise 3
# Train a LinearRegression on the training data. Print the R² score on the test data with
# model.score(X_test, y_test).
# Expected: About 0.932.

""" model = LinearRegression()
model.fit(X_train, y_train) """
# print(model.score(X_test, y_test))

### Exercise 4
# Print each coefficient next to its column name: pd.Series(reg.coef_, index=X.columns). How much
# does a balcony add? How much does one extra km from the centre cost?
# Expected: Balcony about +146 000 kr, every km from the centre about -109 000 kr. rooms is
# negative: with the same area, more rooms means smaller rooms.

# print(pd.Series(model.coef_, index=X.columns))


### Exercise 5
# Predict the price of a new apartment: 65 m², 3 rooms, floor 2, built 1995, in Luthagen, 1.8 km from
# the centre, with balcony, fee 3500 kr. Tip: build a one-row DataFrame with exactly the same
# columns as X.
# Expected: About 3 297 000 kr.
'''Index(['area_m2', 'rooms', 'floor', 'year_built', 'distance_center_km',
       'balcony', 'monthly_fee_kr', 'district_Centrum', 'district_Eriksberg',
       'district_Gottsunda', 'district_Luthagen', 'district_Sävja'],
      dtype='str')'''

""" prediction = model.predict(pd.DataFrame({
    'area_m2': [65],
    'rooms': [3],
    'floor': [2],
    'year_built': [1995],
    'distance_center_km': [1.8],
    'balcony': [1],
    'monthly_fee_kr': [3500],
    'district_Centrum': [0],
    'district_Eriksberg': [0],
    'district_Gottsunda': [0],
    'district_Luthagen': [1],
    'district_Sävja': [0],
}, index=[0])) """

# print(prediction)

### Exercise 6
# Now the webshop. How many customers churned (left) and how many stayed? Use value_counts()
# on churned.
# Expected: 834 stayed (0), 166 churned (1).

#churned_counts = churn['churned'].value_counts()
#print(churned_counts)


###### Machine learning  ·  Exercises 2

### Exercise 7
# Classification: X is all columns except customer_id and churned, y is churned. Split with
# test_size=0.2, random_state=42 and stratify=y. Train a LogisticRegression(max_iter=1000) and
# print the accuracy on the test data.
# Expected: About 0.86.
#print(churn.columns)
'''(['customer_id', 'months_as_customer', 'orders_last_year',
       'avg_order_value', 'days_since_last_order', 'newsletter',
       'support_tickets', 'churned'],
      dtype='str')'''
#X = churn.drop(columns=['customer_id', 'churned'])
#y = churn['churned']

#X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

#LogisticModel = LogisticRegression(max_iter=1000).fit(X_train, y_train)
#print("Logistic Regression Accuracy:", LogisticModel.score(X_test, y_test))

### Exercise 8
# Print predict_proba for the first 5 test customers next to the prediction. What do the two numbers
# in each row mean?
# Expected: Each row: [probability of staying, probability of churning]. The prediction is 1 when the
# second number is above 0.5.

""" print("Predicted probabilities for first 5 test customers:")
probabilities = LogisticModel.predict_proba(X_test.head(5))
predictions = LogisticModel.predict(X_test.head(5)) 
for i in range(5):
    print(f"Customer {i+1}: Prediction={predictions[i]}, Probabilities={probabilities[i]}")
 """
### Exercise 9
# Train a DecisionTreeClassifier(max_depth=3, random_state=42) on the same data. Compare its
# accuracy with the logistic regression.
# Expected: About 0.855: almost the same as the logistic regression.
#DecisionTreeModel = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_train, y_train)
"""print("Decision Tree Accuracy:", DecisionTreeModel.score(X_test, y_test)) """

### Exercise 10
# Print the tree as text with export_text(tree, feature_names=list(Xc.columns)). Which feature does
# the tree ask about first? Does that make sense for a webshop?
# Expected: The first question is days_since_last_order <= 185.5.
#print("Decision Tree Structure:")
#print(export_text(DecisionTreeModel, feature_names=list(X.columns)))

""" X = churn[['orders_last_year', 'avg_order_value']]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

kmeans = KMeans(n_clusters=3, n_init=10, random_state=42)
churn['cluster'] = kmeans.fit_predict(X_scaled)

print(churn['cluster'].value_counts())

print(
    churn.groupby('cluster')[
        ['orders_last_year', 'avg_order_value', 'churned']
    ].mean()
)
 """
### Exercise 12 (challenge)
# Try KNeighborsClassifier with n_neighbors 1, 5 and 15 on the churn data. Print the accuracy for
# each. Which k is best?
# Expected: k=1: 0.745, k=5: 0.83, k=15: 0.83.
# 1. Välj features (X) och målvariabel (y)
X = churn[
    ['orders_last_year', 'avg_order_value']
]  # Eller fler numeriska kolumner
y = churn['churned']

# 2. Dela upp i tränings- och testdata
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. Skala datan (fit_transform på train, bara transform på test!)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 4. Skapa och träna modellen (t.ex. med 5 grannar)
knn1 = KNeighborsClassifier(n_neighbors=1)
knn1.fit(X_train_scaled, y_train)

knn5 = KNeighborsClassifier(n_neighbors=5)
knn5.fit(X_train_scaled, y_train)

knn15 = KNeighborsClassifier(n_neighbors=15)
knn15.fit(X_train_scaled, y_train)

# 5. Gör förutsägelser på testdatan och utvärdera
y_pred_1 = knn1.predict(X_test_scaled)
y_pred_5 = knn15.predict(X_test_scaled)
y_pred_15 = knn15.predict(X_test_scaled)

print('Accuracy:', accuracy_score(y_test, y_pred_1))
print('Accuracy:', accuracy_score(y_test, y_pred_5))
print('Accuracy:', accuracy_score(y_test, y_pred_15))