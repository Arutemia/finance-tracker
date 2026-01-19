# Transaction Tracker


## Video Demo
[Watch here](https://youtu.be/ikqYUYkHpng)

---

## Description
Transaction Tracker is a command line Python application designed to help users record, check, and summarize their income and expenses. 
The goal of creating this project is to provide simple and effective way of tracking daily transactions without the need of third party apps.
This is also created to demonstrate an understanding of Python fundamentals like creating functions and variables, file I/O, CSV handling, 
how to use third party libraries, exception handling, function decomposition and basic testing. All transactions recorded are stored locally in a CSV file.

---

### Features

- Add income and expenses
- Automatically saves data to a CSV file
- Calculates total income and total expenses
- Displays income and expenses with their specific details
- Easy to input details for the user
- Handles invalid user inputs
- Works entirely from the command line

---

### How It Works
The program starts, it checks whether the CSV file exists and whether it contains the required header. 
If the file does not exist or is empty, the program creates it and writes the correct column headers. 

After this check, the program displays a menu that allows the user to choose between adding a transaction, 
viewing transactions, viewing a summary, or exiting the application.

If the user chooses to add a transaction, they are prompted to enter transaction type, amount, category,
and an optional description. The program then automatically assigns the current date to the transaction.
All transactions are appended to the CSV file.

If the user chooses to view transactions, the program reads the stored data from the CSV file 
and displays it in a readable format.

If the user chooses to view summary the program calculates and displays the total income, total expenses, 
and the total current balance based on the saved transactions. 

The program continues running until the user chooses the exit option.

---

### Design Choices
A finance tool should always be simple to use for users. Since I use this type of application daily, 
usability was my main priority when making design decisions. To improve the user experience, I used the questionary library, 
which allows users to select from clear and simple menu-style prompts instead of typing everything manually.

I also chose to make the date automatic so that users do not need to manually check and enter the current date, 
reducing friction and potential input errors. Additionally, I structured the application using small, 
reusable functions instead of writing everything in one large block of code. 
This approach makes the program easier to debug, easier to maintain, 
and allows individual components to be tested independently.

---

### Files
- `project.py`
    Contains the main application logic, including user input handling, adding transaction,
    transaction creation and saving, viewing transactions, and summary calculations.
- `transaction.csv`
    Stores all recorded transactions in CSV format. This file is automatically created if it does not exist.
- `test_project.py`
    Contains unit tests for key functions using `pytest`.
- `requirements.txt`
    Lists third-party libraries required to run the project.
- `README.md` 
    Project documentation

---

### How to Run
1. Make sure you have Python 3 installed on your system.
2. Install the required dependencies by running:
`pip install -r requirements.txt`
3. Run the program using:
`python project.py`
4. Follow the on-screen menu to add transactions, view saved transactions, view the summary, 
or exit the program.

---

### Limitations 

1. No editing or deleting transactions
    At the moment, users can only add, and view transactions and summary. They cannot edit or delete
    existing entries, which limits flexibility.
2. User editing directly the CSV file
    Even though I already placed all caps for my CSV file, someone without knowledge of honor system concept
    used in python would just rather edit values directly inside the CSV file. If done incorrectly, this may
    cause errors or unexpected behavior. 
3. Command-line Interface Only
    The program runs entirely in the command-line, which may not be ideal for users who prefer graphical 
    interfaces.

### Future Improvements

1. Add edit and delete features
    I plan to add the ability to edit and delete transactions so users can correct mistakes or remove 
    outdated entries.
2. Improve UI
    A graphical user interface version could make the application more accessible and user-friendly.
3. Add categories management
    Users could be allowed to create, edit, and manage their own custom categories.









