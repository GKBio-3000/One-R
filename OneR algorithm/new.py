import pandas as pd

#Creation of the dataset
data = {
    'Outlook': ['Sunny', 'Sunny', 'Overcast', 'Rain', 'Rain', 'Rain', 'Overcast', 'Sunny'],
    'Temperature': ['Hot', 'Hot', 'Hot', 'Mild', 'Cool', 'Cool', 'Cool', 'Mild'],
    'Humidity': ['High', 'High', 'High', 'High', 'Normal', 'Normal', 'Normal', 'High'],
    'Play': ['No', 'No', 'Yes', 'Yes', 'Yes', 'No', 'Yes', 'No']
}
df = pd.DataFrame(data)
print(df)

def one_rule(df,attribute,target):
    groups = df.groupby(attribute)

    total_error = 0
    rule = {}

    for value, group in groups:
        # Find most frequent class
        majority_class = group[target].mode()[0]
        
        # Count errors
        errors = len(group[group[target] != majority_class])
        
        rule[value] = majority_class
        total_error += errors
    
    return rule, total_error

target = 'Play'
attributes = ['Outlook', 'Temperature', 'Humidity']

best_attr = None
best_rule = None
min_error = float('inf')

for attr in attributes:
    rule, error = one_rule(df, attr, target)
    print(f"\nAttribute: {attr}")
    print("Rule:", rule)
    print("Error:", error)
    
    if error < min_error:
        min_error = error
        best_attr = attr
        best_rule = rule

print("\nBest Attribute:", best_attr)
print("Best Rule:", best_rule)
print("Minimum Error:", min_error)

def predict(row, attribute, rule):
    value = row[attribute]
    return rule.get(value, None)

new_data = {'Outlook': 'Rain', 'Temperature': 'Cool', 'Humidity': 'Normal'}

prediction = predict(new_data, best_attr, best_rule)
print("\nPrediction:", prediction)

# To test the accuracy
correct = 0

for i, row in df.iterrows():
    pred = predict(row, best_attr, best_rule)
    if pred == row[target]:
        correct += 1

accuracy = correct / len(df)
print("Accuracy:", accuracy)