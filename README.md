# Data Insights API

A simple Flask-based API to process sales data and return insights.

---

# Features

- Get all sales data
- Get total sales amount
- Get category-wise sales summary
- Get top-selling product
- Filter sales data using query parameters

---

# Technologies Used

- Python
- Flask
- JSON

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <repository_link>
```

---

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Run Application

```bash
python app.py
```

---

# API Endpoints

## GET /sales

Returns all sales data.

Example:

```plaintext
/sales
```

Filter Example:

```plaintext
/sales?category=Electronics
```

---

## GET /total-sales

Returns total sales amount.

Example:

```plaintext
/total-sales
```

---

## GET /category-summary

Returns category-wise sales summary.

Example:

```plaintext
/category-summary
```

---

## GET /top-product

Returns product with highest sales.

Example:

```plaintext
/top-product
```

---

# Approach

Sales data is stored in a JSON file.

The application:
1. Loads JSON data
2. Processes data using Python
3. Returns JSON responses using Flask APIs

Reusable functions and basic error handling are implemented for clean code structure.