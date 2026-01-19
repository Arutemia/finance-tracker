from datetime import datetime
import questionary
import csv
import os


def main():
	while True:
		choice = questionary.select(
			"Choose an option",
			choices=[
				"Add transaction",
				"View transactions",
				"View summary",
				"Exit"
			]
		).ask()
		
		if choice == "Add transaction":
			add_transaction()
			
		elif choice == "View transactions":
			view_transactions()
			
		elif choice == "View summary":
			view_summary()
			
		elif choice == "Exit":
			print("Goodbye!🐱")
			break

CSV_FILE = "transaction.csv"


def header_must_exist():
	if not os.path.exists(CSV_FILE) or os.stat(CSV_FILE).st_size == 0:
		with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
			writer = csv.writer(file)
			writer.writerow(["Date", "Transaction type", "Amount", "Category", "Description"])
			
			
#to test the amount
def validate_amount(value):
	try:
		return float(value)
	except ValueError:
		return None
	
#to test row building
def create_row(date, transaction_type, amount, category, description):
	return [date, transaction_type, amount, category, description]

#to test file writing
def create_transaction(row, file=CSV_FILE):
	with open(file, 'a', newline='', encoding='utf-8') as file:
		writer = csv.writer(file)
		writer.writerow(row)
		
#to test calculation
def calculate_summary(file=CSV_FILE):
	
	total_income = 0
	total_expense = 0
	
	with open(file, "r", encoding="utf-8") as file:
		reader = csv.reader(file)
		
		next(reader, None)
		
		for row in reader:
			_, transaction_type, amount, _, _ = row
			amount = float(amount)
			
			if transaction_type.strip() == "Income":
				total_income += amount
			else:
				total_expense += amount
	
	balance = total_income - total_expense
	
	return total_income, total_expense, balance


def add_transaction():
	
	header_must_exist()
	
	print("\n=== Add transaction ===")
	
	transaction_type = questionary.select("Choose transaction type: ",
										  choices=["Income", "Expense"]).ask()
	
	category = questionary.select("Choose a category:",
								  choices=[
											"Food",
											"Bills",
											"Transportation",
											"Shopping",
											"Grocery",
											"Entertainment",
											"Salary",
											"Others"
											]).ask()

	print("You selected: ", category)
	
	while True:
		initial_amount = input("Amount: ")
		amount = validate_amount(initial_amount)
		if amount is not None:
			break
		print("Amount must be a number!")
	
	# Get time now and convert to string
	date = datetime.today().strftime("%Y-%m-%d %H:%M")
	
	description = input("Description: ").strip()
	
	row = create_row(date, transaction_type, amount, category, description)
	create_transaction(row)
	
	print("Transaction added!")


def view_transactions():
	print("\n=== All Transactions ===")
	
	try:
		with open(CSV_FILE, "r") as file:
			reader = csv.reader(file)
			for row in reader:
				print(row)
	except FileNotFoundError:
		print("No transactions yet.")


def view_summary():
	total_income, total_expense, balance = calculate_summary()
	
	print("\n=== Summary ===")
	print(f"Total income: {total_income}")
	print(f"Total expenses: {total_expense}")
	print(f"Balance: {balance}")
	

if __name__ == "__main__":
	main()