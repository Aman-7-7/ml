# 1. Variables & Basic Data Types
model_name = "PricePredictor"   # String (text)
dataset_rows = 1500             # Integer (whole number)
learning_rate = 0.01            # Float (decimal number)
is_trained = False              # Boolean (True or False)

print("Model:", model_name)
print("Total rows:", dataset_rows)

# 2. Basic Math Operations (Used constantly in ML formulas)
train_rows = dataset_rows * 0.80   # 80% for training
test_rows = dataset_rows * 0.20    # 20% for testing

print("Training rows:", int(train_rows))
print("Testing rows:", int(test_rows))

# 3. Updating Variables
accuracy = 0.75
accuracy = accuracy + 0.10         # Model improved by 10%
print(f"New accuracy: {accuracy * 100}%")
