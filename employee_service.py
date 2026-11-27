class EmployeeService:
    def __init__(self):
        self._employees = []
    def add_employee(self, employee_id, name, email, department, salary):
        if not employee_id.strip():
            raise ValueError("Employee ID is required.")
        if not name.strip():
            raise ValueError("Employee name is required.")
        if not email.strip():
            raise ValueError("Email is required.")
        if not department.strip():
            raise ValueError("Department is required.")
        if salary <= 0:
            raise ValueError("Salary must be greater than 0.")
        if self._find_by_id(employee_id):
            raise ValueError("Employee ID already exists.")
        employee = {
            "employee_id": employee_id.strip(),
            "name": name.strip(),
            "email": email.strip(),
            "department": department.strip(),
            "salary": salary
        }
        self._employees.append(employee)
        return employee.copy()
    def list_employees(self):
        return [employee.copy() for employee in self._employees]
    def search_employees(self, term):
        term = term.strip().lower()
        return [
            employee.copy()
            for employee in self._employees
            if term in employee["employee_id"].lower()
            or term in employee["name"].lower()
            or term in employee["email"].lower()
        ]
    def update_department(self, employee_id, department):
        employee = self._find_by_id(employee_id)
        if employee is None:
            raise ValueError("Employee not found.")
        employee["department"] = department
        return employee.copy()
    def delete_employee(self, employee_id):
        employee = self._find_by_id(employee_id)
        if employee is None:
            return False
        self._employees.remove(employee)
        return True
    def _find_by_id(self, employee_id):
        for employee in self._employees:
            if employee["employee_id"].lower() == employee_id.lower():
                return employee
        return None