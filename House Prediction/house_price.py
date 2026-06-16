import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

data = pd.read_csv("bengaluru_house_prices.csv")

print("===== FIRST 5 ROWS =====")
print(data.head())

data = data[['total_sqft', 'bath', 'balcony', 'price']]

data = data.dropna()

data['total_sqft'] = pd.to_numeric(data['total_sqft'], errors='coerce')

data = data.dropna()

print("\nDataset Shape:", data.shape)

X = data[['total_sqft', 'bath', 'balcony' ]]

y = data['price']

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42

)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

accuracy = r2_score(y_test, y_pred)

print(f"\nModel Accuracy: {accuracy * 100:.2f}%")

sqft = float(input("\nEnter total square feet: "))
bath = float(input("Enter number of bathrooms: "))
balcony = float(input("Enter number of balconies: "))

new_house = pd.DataFrame({
    'total_sqft': [sqft],
    'bath': [bath],
   'balcony': [balcony]
})

predicted_price = model.predict(new_house)

print(f"\nPredicted House Price: {predicted_price[0]:.2f} Lakhs")

plt.figure(figsize=(8,6))
plt.scatter(y_test, y_pred)

plt.xlabel("Actual Price")
plt.ylabel("Predicted price")
plt.title("Actual vs Predicted House Prices")

plt.tight_layout()

plt.savefig("predicted_graph.png")

plt.show()

print("\nGraph saved as prediction_graph.png")

