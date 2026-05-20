from flask import Flask, render_template
import csv
import os

app = Flask(__name__)

def read_csv(filename):
    """Read CSV file and return data as list of dictionaries"""
    filepath = os.path.join('data', filename)
    data = []
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            data = list(reader)
    except FileNotFoundError:
        print(f"Error: {filename} not found")
    return data

def calculate_balance(transactions):
    """Calculate total balance from transactions"""
    balance = 0
    for transaction in transactions:
        amount = float(transaction['amount'])
        if transaction['type'] == 'credit':
            balance += amount
        else:
            balance -= amount
    return balance

def calculate_expenses(transactions):
    """Calculate total expenses"""
    total = 0
    for transaction in transactions:
        if transaction['type'] == 'debit':
            total += float(transaction['amount'])
    return total

def calculate_income(transactions):
    """Calculate total income"""
    total = 0
    for transaction in transactions:
        if transaction['type'] == 'credit':
            total += float(transaction['amount'])
    return total

def calculate_loan_summary(loans):
    """Calculate total loan statistics"""
    total_principal = 0
    total_emi = 0
    total_remaining = 0
    
    for loan in loans:
        total_principal += float(loan['principal_amount'])
        total_emi += float(loan['emi'])
        total_remaining += float(loan['remaining_amount'])
    
    return {
        'total_principal': total_principal,
        'total_emi': total_emi,
        'total_remaining': total_remaining,
        'total_paid': total_principal - total_remaining
    }

def get_category_breakdown(transactions):
    """Get expense breakdown by category"""
    categories = {}
    for transaction in transactions:
        if transaction['type'] == 'debit':
            category = transaction['category']
            amount = float(transaction['amount'])
            if category in categories:
                categories[category] += amount
            else:
                categories[category] = amount
    return categories

@app.route('/')
def index():
    # Load data
    transactions = read_csv('transactions.csv')
    loans = read_csv('loans.csv')
    
    # Calculate summaries
    balance = calculate_balance(transactions)
    total_expenses = calculate_expenses(transactions)
    total_income = calculate_income(transactions)
    loan_summary = calculate_loan_summary(loans)
    category_breakdown = get_category_breakdown(transactions)
    
    # Get recent transactions (last 10)
    recent_transactions = transactions[-10:][::-1]  # Reverse to show newest first
    
    # Prepare data for template
    data = {
        'balance': balance,
        'total_expenses': total_expenses,
        'total_income': total_income,
        'recent_transactions': recent_transactions,
        'loans': loans,
        'loan_summary': loan_summary,
        'category_breakdown': category_breakdown
    }
    
    return render_template('index.html', **data)

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)

# Made with Bob
