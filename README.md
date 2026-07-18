🏦 Simple Banking Program

A beginner-friendly Python banking application that allows users to check their balance, deposit money, and withdraw funds through a command-line interface.



📌 Overview

The Simple Banking Program is a menu-driven application that simulates basic banking operations.

Users can:

* View account balance
* Deposit funds
* Withdraw funds
* Exit the application

The project focuses on building programming fundamentals while demonstrating how real-world banking transactions can be modeled using Python.



Features

* View current account balance
* Deposit money into the account
* Withdraw money from the account
* Basic input validation
* Continuous menu system
* Command-line interface



Technologies Used

* Python 3



How to Run

1. Clone the repository

```bash
git clone https://github.com/Abdurrahman-byte/simple-banking-program.git
```

2. Navigate to the project folder

```bash
cd simple-banking-program
```

3. Run the program

```bash
python main.py
```



How to Use

Main Menu

```text
Banking Program

1. Show Balance
2. Deposit
3. Withdrawal
4. Exit
```

Show Balance

Displays the current account balance.

Example:

```text
Your balance is $250.00
```

Deposit Funds

Enter the amount you wish to deposit.

Example:

```text
Enter amount to be deposited: 100
```

Withdraw Funds

Enter the amount you wish to withdraw.

Example:

```text
Enter amount to be withdrawn: 50
```

Exit

Ends the banking session.



Project Structure

```text
simple-banking-program/
│
├── main.py
└── README.md
```



Concepts Practiced

This project helped reinforce:

* Functions
* Loops
* Conditional Statements
* User Input Handling
* Variable Scope
* Program Flow Control
* Basic Financial Calculations
* Menu-Driven Applications



Program Workflow

```text
Start Program
      │
      ▼
Display Menu
      │
      ▼
Select Option
      │
 ┌────┼────┐
 ▼    ▼    ▼
Balance Deposit Withdraw
      │
      ▼
Update Balance
      │
      ▼
Return to Menu
```



Example Session

```text
Banking Program

1. Show Balance
2. Deposit
3. Withdrawal
4. Exit

Enter Choice(1-4): 2

Enter amount to be deposited: 100

Your balance is $100.00
```



Future Improvements

* Save account data using JSON
* PIN authentication
* Transaction history
* Multiple bank accounts
* Tkinter GUI version
* Account statements
* Simulated ATM interface
* Database integration



Known Issues

The current version contains a few bugs that can be improved:

Withdrawal Amount

The withdrawal function currently uses:

```python
amount = input(...)
```

It should convert the input to a number:

```python
amount = float(input(...))
```

Missing Return Value

The withdrawal function should return the withdrawal amount when the transaction is successful.

Example:

```python
return amount
```

Exit Option

After selecting option 4, the program prints a goodbye message but does not stop the loop.

A fix would be:

```python
is_running = False
```

inside the Exit option.



Author

Abdurrahman

Python Developer | Aspiring AI/ML Engineer



Project Goal

This project was built to practice Python fundamentals by creating a simple banking application. It demonstrates how functions, loops, conditionals, and user input can work together to simulate real-world financial operations.

The project serves as a foundation for more advanced banking systems involving data persistence, authentication, and graphical user interfaces.
