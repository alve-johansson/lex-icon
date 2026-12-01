from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
from sklearn.linear_model import LinearRegression
import seaborn as sns

DATA = Path(__file__).parent # the folder this .py file is in
df = pd.read_csv(DATA / "apartments.csv")

#1
#print(sklearn.__version__, pd.__version__)

#2
#print(df.head(), df.shape)

#3
#print(df.describe())

#4
#print(df.groupby("district").mean())

#5
# We want to predict price_kr. Which column is the label (y)? Name three columns you would use as
# features (X). Is this regression or classification
'''I would use price_kr as the label (y). Three columns I would use as features (X) are size_m2, year_built, and distance_center_km. This is a regression problem because we are predicting a continuous variable (price_kr).'''

#6

#For each case, say if it's supervised or unsupervised, and if supervised, regression or
#classification.

#a) Guess tomorrow's temperature
'''This is a supervised learning problem, specifically regression, because we are predicting a continuous variable (temperature) based on historical data.'''
#b) Sort emails into spam / not spam
'''This is a supervised learning problem, specifically classification, because we are predicting a categorical variable (spam or not spam) based on labeled data.'''
#c) Find groups of similar customers, without any labels
'''This is an unsupervised learning problem, specifically clustering, because we are finding groups of similar customers without any labels.'''

#d) Guess how many minutes a delivery will take
'''This is a supervised learning problem, specifically regression, because we are predicting a continuous variable (delivery time) based on historical data.'''

#e) Decide if a photo shows a cat or a dog
'''This is a supervised learning problem, specifically classification, because we are predicting a categorical variable (cat or dog) based on labeled data.'''

#f) Find unusual bank transactions without knowing which ones are fraud
'''This is an unsupervised learning problem, specifically anomaly detection, because we are identifying unusual bank transactions without any labeled data indicating which transactions are fraudulent.'''

#7 Make a scatter plot with area_m2 on the x-axis and price_kr on the y-axis. Add axis labels and a
#title. What pattern do you see?
""" fig, ax = plt.subplots(figsize=(9, 5))

sns.scatterplot(data=df, x='area_m2', y='price_kr', alpha=0.4, ax=ax)

ax.set_title('scatter: area and price')
ax.set_xlabel('the area')
ax.set_ylabel('the price')

plt.show() """

#8 Your first model. Train a LinearRegression with only area_m2 as the feature. Print model.coef_ and
#model.intercept_. What does the coefficient mean in kronor?

#model = LinearRegression()
#model.fit(df[['area_m2']], df['price_kr'])

#print("Coefficient:", model.coef_[0])
#print("Intercept:", model.intercept_)

"""The coeefficient represents the change in price_kr for each additional square meter of area_m2. 
In other words, for every 1 m2 increase in area, the price is expected to increase by the value of the coefficient in kronor. 
The intercept represents the estimated price when the area is 0 m2. """

###Exercise 9
#Use the model to predict the price of a 70 m² apartment.

#prediction = model.predict([[70]])
#print("Predicted price for 70 m² apartment:", prediction[0])

###Exercise 10
#Predict the price of three apartments in one call: 30, 70 and 120 m². Does the difference between
#them match the coefficient?
#Expected: About 1 639 000, 3 166 000 and 5 075 000 kr. 50 m² more = about 1.9 million more
#(50 × 38 000).

#predictions = model.predict([[30], [70], [120]])
#print("Predicted prices for 30, 70 and 120 m² apartments:", predictions)

#Exercise 11 (challenge)

#Train a new model with two features, area_m2 and distance_center_km. Predict a 70 m²
#apartment 1 km from the centre and one 8 km from the centre. How big is the difference?
""" model = LinearRegression()
model.fit(df[['area_m2', 'distance_center_km']], df['price_kr'])

predictions = model.predict([[70, 1], [70, 8]])
print(f"Predicted prices:\n for 70 m² apartments at 1 km: {predictions[0]:.0f} SEK\n for 70 m² apartments 8 km from the centre: {predictions[1]:.0f} SEK")
 """