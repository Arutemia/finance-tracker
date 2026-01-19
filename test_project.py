import csv
from project import validate_amount, create_row, create_transaction, calculate_summary


def test_validate_amount():
	assert validate_amount("1") == 1
	assert validate_amount("1.1") == 1.1
	assert validate_amount("amount") is None
	assert validate_amount("") is None
	
	
def test_create_row():
	row = create_row("2025-12-07 16:39", "Income", "2500", "Salary", "Work")
	assert row == ["2025-12-07 16:39", "Income", "2500", "Salary", "Work"]
	

def test_create_transaction(tmp_path):
	test_file = tmp_path / "data.csv"
	
	row = create_row("2025-12-07 16:39", "Income", "2500", "Salary", "Work")
	
	create_transaction(row, file=test_file)
	
	with open(test_file, 'r', newline='', encoding='utf-8') as file:
		reader = csv.reader(file)
		written_row = next(reader)
		
	assert written_row == ["2025-12-07 16:39", "Income", "2500", "Salary", "Work"]
	
def test_calculate_summary(tmp_path):
	
	test_file = tmp_path / "data.csv"
	
	with open(test_file, 'w', newline='', encoding='utf-8') as file:
		writer = csv.writer(file)
		writer.writerow(["Date", "Transaction type", "Amount", "Category", "Description"])
		writer.writerow(["2025-12-07 16:39", "Income", "2500", "Salary", "Work"])
		writer.writerow(["2025-12-07 16:40", "Expense", "2300", "Entertainment", "Steam game"])
	
	total_income, total_expense, balance = calculate_summary(file=test_file)
	
	assert total_income == 2500
	assert total_expense == 2300
	assert balance == 200