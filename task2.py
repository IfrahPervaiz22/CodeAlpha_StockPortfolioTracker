import tkinter as tk
from tkinter import messagebox

# Predefined stock prices (dictionary)
stock_prices = {
    "AAPL": 180,  # Apple
    "TSLA": 250,  # Tesla
    "GOOGL": 140, # Google
    "AMZN": 135,  # Amazon
    "MSFT": 330   # Microsoft
}

portfolio = {}  # to store user stocks and quantities


def add_stock():
    """Add stock and quantity to portfolio"""
    stock = stock_entry.get().upper()
    try:
        qty = int(quantity_entry.get())
    except ValueError:
        messagebox.showerror("Invalid Input", "Quantity must be a number!")
        return

    if stock not in stock_prices:
        messagebox.showerror("Invalid Stock", f"Stock {stock} not found in price list!")
        return

    # Add/update portfolio
    if stock in portfolio:
        portfolio[stock] += qty
    else:
        portfolio[stock] = qty

    update_display()
    stock_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)


def calculate_total():
    """Calculate total investment"""
    total = 0
    details = []
    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        value = price * qty
        details.append(f"{stock} ({qty} × {price}) = ${value}")
        total += value

    result_text = "\n".join(details) + f"\n\nTotal Investment = ${total}"
    result_display.config(text=result_text)


def update_display():
    """Update portfolio display"""
    portfolio_display.config(text="Portfolio: " + str(portfolio))


# GUI setup
root = tk.Tk()
root.title("Stock Portfolio Tracker")

# Stock input
stock_label = tk.Label(root, text="Enter Stock Symbol:", font=("Helvetica", 12))
stock_label.pack()
stock_entry = tk.Entry(root, font=("Helvetica", 12))
stock_entry.pack(pady=5)

# Quantity input
quantity_label = tk.Label(root, text="Enter Quantity:", font=("Helvetica", 12))
quantity_label.pack()
quantity_entry = tk.Entry(root, font=("Helvetica", 12))
quantity_entry.pack(pady=5)

# Buttons
add_button = tk.Button(root, text="Add Stock", command=add_stock, font=("Helvetica", 12))
add_button.pack(pady=5)

calc_button = tk.Button(root, text="Calculate Total", command=calculate_total, font=("Helvetica", 12))
calc_button.pack(pady=5)

# Portfolio display
portfolio_display = tk.Label(root, text="Portfolio: {}", font=("Helvetica", 12))
portfolio_display.pack(pady=5)

# Result display
result_display = tk.Label(root, text="", font=("Helvetica", 12), justify="left")
result_display.pack(pady=10)

root.mainloop()
