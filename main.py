from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime

def main():
    employees = get_employees()
    for employee in employees:
        print(f'Расчет зарплаты для {employee["name"]}:')
        salary = calculate_salary(employee)
        print(f'Зарплата: {salary}')
        print(datetime.today())
if __name__ == "__main__":
    main()
    datetime.today()

