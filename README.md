# 💰 Personal Financial Dashboard

A simple, elegant single-page web application built with Flask that displays personal financial data from local CSV files. Track your bank transactions, loans, and expenses all in one place.

## 📋 Features

- **Bank Account Summary**: View total balance, income, and expenses
- **Recent Transactions**: Display last 10 transactions with color-coded types
- **Loan Management**: Track multiple loans with EMI details
- **Expense Breakdown**: Visual chart showing spending by category
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Clean UI**: Modern gradient design with intuitive cards and tables

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Navigate to the project directory**:
   ```bash
   cd financial-dashboard
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

1. **Start the Flask server**:
   ```bash
   python app.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://127.0.0.1:5000
   ```

3. **To stop the server**, press `Ctrl+C` in the terminal.

## 📁 Project Structure

```
financial-dashboard/
├── app.py                  # Flask application (main backend)
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── data/                  # CSV data files
│   ├── transactions.csv   # Bank transaction records
│   └── loans.csv          # Loan and EMI details
├── templates/             # HTML templates
│   └── index.html         # Main dashboard page
└── static/                # Static assets
    └── style.css          # Stylesheet
```

## 📊 Data Format

### transactions.csv

Contains bank transaction records with the following columns:

| Column      | Description                          | Example         |
|-------------|--------------------------------------|-----------------|
| date        | Transaction date (YYYY-MM-DD)        | 2026-05-01      |
| description | Transaction description              | Salary Credit   |
| category    | Expense/Income category              | Income          |
| amount      | Transaction amount                   | 75000           |
| type        | Transaction type (credit/debit)      | credit          |

**Sample Data**:
```csv
date,description,category,amount,type
2026-05-01,Salary Credit,Income,75000,credit
2026-05-02,Grocery Store,Food,3500,debit
2026-05-03,Electric Bill,Utilities,1200,debit
```

### loans.csv

Contains loan and EMI information with the following columns:

| Column            | Description                    | Example      |
|-------------------|--------------------------------|--------------|
| loan_type         | Type of loan                   | Home Loan    |
| bank              | Bank/Lender name               | HDFC Bank    |
| principal_amount  | Original loan amount           | 5000000      |
| interest_rate     | Annual interest rate (%)       | 8.5          |
| emi               | Monthly EMI amount             | 43391        |
| tenure_months     | Total loan tenure (months)     | 240          |
| remaining_months  | Months remaining               | 180          |
| remaining_amount  | Outstanding loan amount        | 3750000      |

**Sample Data**:
```csv
loan_type,bank,principal_amount,interest_rate,emi,tenure_months,remaining_months,remaining_amount
Home Loan,HDFC Bank,5000000,8.5,43391,240,180,3750000
Car Loan,ICICI Bank,800000,9.0,16578,60,36,480000
```

## 🎨 Customization

### Adding More Transactions

1. Open `data/transactions.csv`
2. Add new rows following the format above
3. Refresh the browser to see updates

### Adding More Loans

1. Open `data/loans.csv`
2. Add new loan entries
3. Refresh the browser to see updates

### Modifying the UI

- **Colors**: Edit `static/style.css` to change color schemes
- **Layout**: Modify `templates/index.html` for structural changes
- **Calculations**: Update `app.py` for custom financial calculations

## 🔧 Technical Details

### Backend (Flask)

- **Framework**: Flask 3.0.0
- **Data Processing**: Python CSV module
- **Calculations**: Custom functions for balance, expenses, and loan summaries

### Frontend

- **HTML5**: Semantic markup
- **CSS3**: Modern styling with gradients and flexbox/grid
- **JavaScript**: Chart.js for data visualization
- **Responsive**: Mobile-first design approach

### Key Functions in app.py

- `read_csv()`: Loads CSV data into Python dictionaries
- `calculate_balance()`: Computes current account balance
- `calculate_expenses()`: Sums all debit transactions
- `calculate_income()`: Sums all credit transactions
- `calculate_loan_summary()`: Aggregates loan statistics
- `get_category_breakdown()`: Groups expenses by category

## 📈 Dashboard Components

1. **Summary Cards**: Quick overview of key financial metrics
   - Current Balance
   - Total Income
   - Total Expenses
   - Monthly EMI

2. **Recent Transactions Table**: Last 10 transactions with details

3. **Loan Summary**: 
   - Mini cards showing total principal, paid amount, and remaining
   - Detailed table with all loan information

4. **Expense Breakdown Chart**: Interactive doughnut chart showing spending by category

## 🛠️ Troubleshooting

### Port Already in Use

If port 5000 is already in use, modify `app.py`:
```python
app.run(debug=True, host='127.0.0.1', port=5001)  # Change port
```

### CSV File Not Found

Ensure CSV files are in the `data/` directory and properly formatted.

### Module Not Found Error

Make sure you've activated the virtual environment and installed dependencies:
```bash
pip install -r requirements.txt
```

## 🔒 Security Note

This application is designed for **local use only**. Do not expose it to the internet without proper security measures:
- Disable debug mode in production
- Add authentication
- Use HTTPS
- Validate and sanitize all inputs

## 📝 License

This project is open source and available for personal use.

## 🤝 Contributing

Feel free to fork, modify, and enhance this application for your needs!

## 📧 Support

For issues or questions, please check the troubleshooting section or review the code comments.

---

**Happy Financial Tracking! 💰📊**