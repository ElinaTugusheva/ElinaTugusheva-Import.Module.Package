def calculate_salary(employee):
    base_salary = employee['base_salary']
    bonuses = employee.get('bonuses', 0)
    return base_salary + bonuses