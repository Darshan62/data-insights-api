from flask import Flask, jsonify, request
import json

# Create Flask application
app = Flask(__name__)

# FUNCTION TO LOAD SALES DATA

def load_data():

    try:
        with open('sales_data.json', 'r') as file:
            data = json.load(file)

        return data

    except FileNotFoundError:
        return []

#home route

@app.route('/')
def home():

    return jsonify({
        "message": "Data Insights API Running"
    })


@app.route('/sales', methods=['GET'])
def get_sales():

    # Load data
    data = load_data()

    # Query parameter
    category = request.args.get('category')

    # Filter by category
    if category:

        data = [
            item for item in data
            if item['category'].lower() == category.lower()
        ]

    return jsonify(data)

# GET TOTAL SALES

@app.route('/total-sales', methods=['GET'])
def total_sales():

    data = load_data()

    # Error handling
    if not data:

        return jsonify({
            "error": "No sales data available"
        }), 400

    # Calculate total sales
    total = sum(item['sales'] for item in data)

    return jsonify({
        "total_sales": total
    })

# GET CATEGORY SUMMARY

@app.route('/category-summary', methods=['GET'])
def category_summary():

    data = load_data()

    summary = {}

    # Group sales by category
    for item in data:

        category = item['category']

        if category in summary:

            summary[category] += item['sales']

        else:

            summary[category] = item['sales']

    return jsonify(summary)

# GET TOP PRODUCT

@app.route('/top-product', methods=['GET'])
def top_product():

    data = load_data()

    # Error handling
    if not data:

        return jsonify({
            "error": "No sales data available"
        }), 400

    # Find highest sales product
    top = max(
        data,
        key=lambda x: x['sales']
    )

    return jsonify(top)

# Run app
if __name__ == '__main__':

    app.run(debug=True)