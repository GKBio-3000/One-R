# 🧠 One Rule (1R) Algorithm in Python

This project demonstrates the implementation of the **One Rule (1R) Algorithm**, one of the simplest machine learning classification techniques, using Python and Pandas.

---

## 📌 What is 1R?

The **One Rule (1R)** algorithm is a basic classification algorithm that:

* Generates one rule for each attribute in the dataset
* Selects the rule with the **minimum error**
* Uses only a **single feature** for prediction

It is often used as a **baseline model** in machine learning.

---

## 📂 Project Structure

```
.
├── 1r_algorithm.py
├── README.md
```

---

## ⚙️ Requirements

* Python 3.x
* Pandas

Install dependencies:

```
pip install pandas
```

---

## 📊 Dataset Used

A small sample dataset is used:

| Outlook  | Temperature | Humidity | Play |
| -------- | ----------- | -------- | ---- |
| Sunny    | Hot         | High     | No   |
| Sunny    | Hot         | High     | No   |
| Overcast | Hot         | High     | Yes  |
| Rain     | Mild        | High     | Yes  |
| Rain     | Cool        | Normal   | Yes  |
| Rain     | Cool        | Normal   | No   |
| Overcast | Cool        | Normal   | Yes  |
| Sunny    | Mild        | High     | No   |

---

## 🚀 How It Works

1. Load dataset into a Pandas DataFrame
2. For each attribute:

   * Group data by attribute values
   * Find the **majority class**
   * Calculate classification errors
3. Select the attribute with the **lowest error**
4. Generate classification rules
5. Use the rule for prediction

---

## 🧪 Example Output

```
Attribute: Outlook
Rule: {'Sunny': 'No', 'Overcast': 'Yes', 'Rain': 'Yes'}
Error: 1

Best Attribute: Outlook
Minimum Error: 1
```

---

## 🔮 Prediction Example

```
Input:
Outlook = Rain

Output:
Play = Yes
```

---

## 📈 Accuracy Calculation

The model evaluates performance using:

Accuracy = Correct Predictions / Total Predictions

---

## 🧩 Code Overview

### Main Functions:

* `one_rule(df, attribute, target)`

  * Generates rule for a single attribute
  * Calculates total error

* `predict(row, attribute, rule)`

  * Predicts output for new data

---

## 👨‍💻 Author

Gautham Krishna Kumar


---

## 📜 License

This project is open-source and free to use for educational purposes.
