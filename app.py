from employee_service import EmployeeService
def show_menu():
    print("\n=== Employee Management ===")
    print("1. Add Employee")
    print("2. List Employees")
    print("3. Search Employee")
    print("4. Update Department")
    print("5. Delete Employee")
    print("6. Exit")
def main():
    service = EmployeeService()
    while True:
        show_menu()
        choice = input("Choose an option: ")
        if choice == "1":
            employee_id = input("Employee ID: ")
            name = input("Name: ")
            email = input("Email: ")
            department = input("Department: ")
            salary = float(input("Salary: "))
            try:
                service.add_employee(
                    employee_id,
                    name,
                    email,
                    department,
                    salary
                )
                print("Employee added.")
            except ValueError as error:
                print("Error:", error)
        elif choice == "2":
            employees = service.list_employees()
            if not employees:
                print("No employees found.")
            for employee in employees:
                print(employee)
        elif choice == "3":
            term = input("Enter ID, Name or Email: ")
            matches = service.search_employees(term)
            if not matches:
                print("No matching employees.")
            for employee in matches:
                print(employee)
        elif choice == "4":
            employee_id = input("Employee ID: ")
            department = input("New Department: ")
            try:
                service.update_department(employee_id, department)
                print("Department updated.")
            except ValueError as error:
                print("Error:", error)
        elif choice == "5":
            employee_id = input("Employee ID: ")
            if service.delete_employee(employee_id):
                print("Employee deleted.")
            else:
                print("Employee not found.")
        elif choice == "6":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")
if __name__ == "__main__":
    main()