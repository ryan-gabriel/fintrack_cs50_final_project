import numpy as np
import matplotlib.pyplot as plt
import csv
import pyfiglet
from datetime import datetime
from colorama import init, Fore
from operator import itemgetter

def logo(text, font='standard'):
    figlet = pyfiglet.Figlet(font=font)
    print(figlet.renderText(text))

def is_valid_date(date_text):
    try:
        datetime.strptime(date_text, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def add_transaction(transactions, balance, amount, date):
    for i, (amt, dt) in enumerate(transactions):
        if dt == date:
            transactions[i] = (amt + amount, date)
            balance += amount
            return transactions, balance
    transactions.append((amount, date))
    balance += amount
    return transactions, balance

def add_investment(investments, balance, amount, date):
    for i, (amt, dt) in enumerate(investments):
        if dt == date:
            investments[i] = (amt + amount, date)
            balance += amount
            return investments, balance
    investments.append((amount, date))
    balance += amount
    return investments, balance

def save_data(transactions, investments, filename):
    with open(filename, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Type', 'Amount', 'Date'])
        for amount, date in transactions:
            writer.writerow(['Transaction', amount, date])
        for amount, date in investments:
            writer.writerow(['Investment', amount, date])
    print(f"Data saved to {filename}")

def load_data(filename):
    transactions = []
    investments = []
    balance = 0
    try:
        with open(filename, 'r', newline='') as csvfile:
            reader = csv.reader(csvfile)
            for row in reader:
                if row[0] == 'Transaction':
                    amount = float(row[1])
                    date = row[2]
                    transactions.append((amount, date))
                    balance += amount
                elif row[0] == 'Investment':
                    amount = float(row[1])
                    date = row[2]
                    investments.append((amount, date))
                    balance += amount
        print(f"Data loaded from {filename}")
    except FileNotFoundError:
        print(Fore.RED + f"File with name {filename} not found" + Fore.RESET)
    except Exception as e:
        print(Fore.RED + f"Error loading data: {str(e)}" + Fore.RESET)
    return transactions, investments, balance

def plot_balance_trend(transactions):
    if not transactions:
        print("No transaction data to plot.")
        return
    all_transactions = sorted(transactions, key=itemgetter(1))

    dates = []
    daily_income = []
    daily_expense = []

    current_date = all_transactions[0][1]

    for amount, date in all_transactions:
        if date != current_date:
            dates.append(current_date)
            daily_income.append(sum([amt for amt, dt in all_transactions if dt == current_date and amt > 0]))
            daily_expense.append(sum([abs(amt) for amt, dt in all_transactions if dt == current_date and amt < 0]))
            current_date = date

    dates.append(current_date)
    daily_income.append(sum([amt for amt, dt in all_transactions if dt == current_date and amt > 0]))
    daily_expense.append(sum([abs(amt) for amt, dt in all_transactions if dt == current_date and amt < 0]))

    plt.figure(figsize=(12, 6))
    plt.plot(dates, daily_income, marker='o', linestyle='-', color='g', label='Daily Income')
    plt.plot(dates, daily_expense, marker='o', linestyle='-', color='r', label='Daily Expense')

    plt.title('Daily Income and Expense Trend')
    plt.xlabel('Date')
    plt.ylabel('Amount ($)')
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()

def plot_investment_and_return(investments):
    if not investments:
        print("No investment or return data to plot.")
        return

    investment = [(amount, date) for amount, date in investments if amount < 0]
    returns = [(amount, date) for amount, date in investments if amount > 0]

    investment_dates = [date for _, date in investment]
    return_dates = [date for _, date in returns]

    all_dates = sorted(set(investment_dates + return_dates), key=lambda date: datetime.strptime(date, '%Y-%m-%d'))

    investment_amount_map = {date: 0 for date in all_dates}
    return_amount_map = {date: 0 for date in all_dates}

    for amount, date in investment:
        investment_amount_map[date] -= amount 

    for amount, date in returns:
        return_amount_map[date] += amount

    investment_amounts = [investment_amount_map[date] for date in all_dates]
    return_amounts = [return_amount_map[date] for date in all_dates]

    plt.figure(figsize=(12, 6))

    plt.bar(all_dates, investment_amounts, alpha=0.5, color='b', label='Investment (Expense)')
    plt.bar(all_dates, return_amounts, alpha=0.5, color='g', label='Return (Income)')

    plt.title('Investment and Return Trend Over Time')
    plt.xlabel('Date')
    plt.ylabel('Amount ($)')
    plt.xticks(all_dates, rotation=45)
    plt.grid(True, axis='y', linestyle='--', alpha=0.7)
    plt.legend()
    plt.tight_layout()
    plt.show()

def main():
    transactions = []
    investments = []
    balance = 0

    try:
        logo("FINTRACK")

        while True:
            print("\nMenu:")
            print("1. Add Income")
            print("2. Add Expense")
            print("3. Add Investment")
            print("4. Add Investment Return")
            print("5. View Balance")
            print("6. Save Data")
            print("7. Load Data")
            print("8. Visualize Income and Expense")
            print("9. Visualize Investment and Investment Return")
            print("10. Exit")
            
            choice = input("Choose an option: ")
            
            if choice == '1':
                amount = float(input("Enter income amount: "))
                date = input("Enter date (YYYY-MM-DD): ")
                if is_valid_date(date):
                    transactions, balance = add_transaction(transactions, balance, amount, date)
                    print(f"Income of ${amount} on {date} added.")
                else:
                    print(Fore.RED + "Invalid date" + Fore.RESET)

            elif choice == '2':
                amount = float(input("Enter expense amount: "))
                date = input("Enter date (YYYY-MM-DD): ")
                if is_valid_date(date):
                    transactions, balance = add_transaction(transactions, balance, -amount, date)
                    print(f"Expense of ${amount} on {date} added.")
                else:
                    print(Fore.RED + "Invalid date" + Fore.RESET)

            elif choice == '3':
                amount = float(input("Enter investment amount: "))
                date = input("Enter date (YYYY-MM-DD): ")
                if is_valid_date(date):
                    investments, balance = add_investment(investments, balance, -amount, date)
                    print(f"Investment of ${amount} on {date} added.")
                else:
                    print(Fore.RED + "Invalid date" + Fore.RESET)

            elif choice == '4':
                amount = float(input("Enter investment return amount: "))
                date = input("Enter date (YYYY-MM-DD): ")
                if is_valid_date(date):
                    investments, balance = add_investment(investments, balance, amount, date)
                    print(f"Investment return of ${amount} on {date} added.")
                else:
                    print(Fore.RED + "Invalid date" + Fore.RESET)

            elif choice == '5':
                print(f"Current balance: ${balance:.2f}")

            elif choice == '6':
                filename = input("Filename: ")
                if '.' in filename and filename[-4:] != '.csv':
                    print(Fore.RED + "Invalid filename" + Fore.RESET)
                elif '.csv' not in filename:
                    filename = filename + ".csv"
                    save_data(transactions, investments, filename)
                else:
                    save_data(transactions, investments, filename)

            elif choice == '7':
                filename = input("Filename: ")
                if('.' in filename and filename[-4:] != '.csv'):
                    print(Fore.RED + "Invalid filename" + Fore.RESET)
                elif('.csv' not in filename):
                    filename = filename + ".csv"
                    transactions, investments, balance = load_data(filename)
                else:
                    transactions, investments, balance = load_data(filename)
           
            elif choice == '8':
                plot_balance_trend(transactions)
            
            elif choice == '9':
                plot_investment_and_return(investments)
            
            elif choice == '10':
                print(Fore.RED + "Exiting the program." + Fore.RESET)
                break

            else:
                print(Fore.RED + "Invalid choice. Please try again." + Fore.RESET)
    except Exception as e:
        print("Error occurred. Exiting Program: " + Fore.RED + str(e) + Fore.RESET)

if __name__ == "__main__":
    main()
