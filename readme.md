# FinTrack

#### Video Demo: https://youtu.be/uDjlnhKP8Eo?si=Qz_YrOhfj2b9i71L

#### Description:
FinTrack is a financial tracking and visualization tool to help users manage and analyze their financial activities. With FinTrack, users can record income, expenses, investments, and returns, while also visualizing their financial trends over time.

### Features:

1. **Income and Expense Management**:
   - Add and track daily income and expenses.
   - View a comprehensive list of all transactions with their respective dates.
   - Calculate the total balance based on the recorded transactions.

2. **Investment Tracking**:
   - Record investments and investment returns.
   - Manage and update investment records, including the dates and amounts.
   - Visualize investment and return trends to understand the financial growth or losses over time.

3. **Data Persistence**:
   - Save financial data to a CSV file for easy access and backup.
   - Load previously saved data to continue tracking from where you left off.

4. **Data Visualization**:
   - Plot daily income and expense trends to monitor financial habits and patterns.
   - Display investment and return trends, helping users to analyze their investment performance.

### Project Structure:

- `project.py`: The main file containing the primary functionality of the application, including income/expense tracking, investment tracking, and data visualization.
  - **Main Function**: Manages the application's main workflow and user interactions.
  - **add_transaction()**: Adds income or expense transactions and updates the balance.
  - **add_investment()**: Records investments and investment returns, updating the balance.
  - **save_data()**: Saves the recorded transactions and investments to a CSV file.
  - **load_data()**: Loads data from a CSV file, including transactions, investments, and the current balance.
  - **plot_balance_trend()**: Visualizes the daily income and expense trends.
  - **plot_investment_and_return()**: Visualizes the investment and return trends.
  - **is_valid_date()**: Helper function to validate date inputs.
  - **logo()**: Displays the project's logo using ASCII art.

- `test_project.py`: Contains test functions for verifying the functionality of the project's core features.
  - **test_add_transaction()**: Tests the `add_transaction` function.
  - **test_add_investment()**: Tests the `add_investment` function.
  - **test_save_and_load_data()**: Tests the data saving and loading functionality.

- `requirements.txt`: Lists the pip-installable libraries used in the project, including:
  - `numpy`
  - `matplotlib`
  - `csv`
  - `pyfiglet`
  - `datetime`
  - `colorama`

### How to Use:
1. Clone the repository and navigate to the project directory.
2. Install the required libraries using `pip install -r requirements.txt`.
3. Run the application using `python project.py`.
4. Follow the on-screen instructions to manage your financial data.

### Future Enhancements:
- Implementing more detailed data analytics features, such as monthly summaries and category-based spending analysis.
- Adding support for exporting data to other formats, such as Excel or PDF.
- Integrating real-time data feeds for tracking stock prices and other financial metrics.