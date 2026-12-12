# 🧾 Mini Billing System (Python)

A beginner-friendly command-line billing system developed using Python. This project calculates the total bill, automatically applies discounts, and generates a formatted product receipt.

## 🚀 Features

- Accepts product name, price, and quantity from the user.
- Calculates the subtotal automatically.
- Applies a **10% discount** on purchases of ₹1,000 or more.
- Calculates the discounted amount and final bill.
- Validates price and quantity.
- Generates a formatted billing receipt.

## 🛠️ Technologies Used

- **Language:** Python 3
- **Concepts:** Variables, Data Types, User Input, Type Conversion, Arithmetic Operators, Conditional Statements, and f-Strings.

## 📂 Project Structure

```text
Mini-Billing-System/
│
├── billing_system.py
├── README.md
├── .gitignore
└── LICENSE
```

## ⚙️ How To Run

### 1. Clone the repository

```bash
git clone https://github.com/PritamCodesStudio/Mini-Billing-System.git
```

### 2. Navigate to the project folder

```bash
cd Mini-Billing-System
```

### 3. Run the Python program

```bash
python billing_system.py
```

## 💡 Discount Rules

| Purchase Amount | Discount |
|---|---|
| Below ₹1,000 | 0% |
| ₹1,000 or above | 10% |

### Example

**Input:**
```text
Product Name: Keyboard
Price: 600
Quantity: 2
```

**Output:**
```text
================================
         PRODUCT RECEIPT
================================

Product Name: Keyboard
Price (Per Unit): Rs 600.00
Quantity: 2

Total Amount: Rs 1200.00
Discount Applicable: 10.00%
Discounted Amount: Rs 120.00
Final Amount: Rs 1080.00

================================
```

## 🎯 Learning Objectives

This project was created to practice fundamental Python programming concepts and understand how basic real-world billing calculations work.

## 🔮 Future Improvements

- Multiple product billing.
- GST calculation.
- Receipt generation in PDF format.
- User-friendly graphical interface.
- Exception handling for invalid inputs.
- Product database integration.

## 👨‍💻 Author

**Pritam**

B.Sc. Computer Science Student | Python Learner

---

⭐ If you find this project useful, consider giving it a star!

