import csv
from utils import get_valid_int, get_non_empty_input, save_employees
from employee import Employee


employees = []

def add_skills():
    skills    = []
    while True:
        skill = get_non_empty_input("Enter Employee Skills: ")
        if skill == "done":
            break
        skills.append(skill)
    return skills

def add_salary():
    while True:
        try:
            salary = int(input("Enter Employee Salary: "))
            break
        except ValueError as error:
            print(f"Invalid input: {error} Please try again.")
    return salary

def enter_employee_details():
    print("--------Enter Employee Details---------")
    id   = get_valid_int("Enter Employee ID: ")
    name = get_non_empty_input("Enter Employee Name: ")
    age  = get_valid_int("Enter Employee Age: ")
    department  = get_non_empty_input("Enter Employee Department: ")
    skills  = add_skills()
    while True:
        try:
            salary   = add_salary()
            employee = Employee(id, name, age, department, salary, skills)
            break
        except ValueError as error:
            print(f"Invalid input: {error} Please try again.")
    employee = Employee(id, name, age, department, salary, skills)
    employees.append(employee)
    # employee.display_employee()
    save_employees(employees)
    print(f"{name} added.\n")




def show_all_employees():

    # Check if employees exist
    if not employees:
        print("No employees added yet.")
        return

    # Display sorting options
    print("\n========== Sort Employees ==========")
    print("1. View without sorting")
    print("2. Sort by salary (low to high)")
    print("3. Sort by salary (high to low)")
    print("4. Sort by age (youngest to oldest)")
    print("5. Sort by age (oldest to youngest)")
    print("6. Sort by department (A-Z)")

    choice = input("Enter your choice: ").strip()

    # Sort employees based on user selection
    if choice == "1":
        sorted_employees = employees

    elif choice == "2":
        sorted_employees = sorted(
            employees, key=lambda employee: employee.salary
        )

    elif choice == "3":
        sorted_employees = sorted(
            employees, key=lambda employee: employee.salary,
            reverse=True
        )

    elif choice == "4":
        sorted_employees = sorted(
            employees, key=lambda employee: employee.employee_age
        )

    elif choice == "5":
        sorted_employees = sorted(
            employees, key=lambda employee: employee.employee_age,
            reverse=True
        )

    elif choice == "6":
        sorted_employees = sorted(
            employees,
            key=lambda employee: employee.employee_department.lower()
        )

    else:
        print("Invalid sorting option. Please try again.")
        return

    # Display the sorted employee records
    print("\n========== Employee List ==========")

    for employee in sorted_employees:
        employee.display_employee()


    # Display sorting options
    print("\n========== Sort Employees ==========")
    print("1. View without sorting")
    print("2. Sort by salary (low to high)")
    print("3. Sort by salary (high to low)")
    print("4. Sort by age (youngest to oldest)")
    print("5. Sort by age (oldest to youngest)")
    print("6. Sort by department (A-Z)")

    choice = input("Enter your choice: ").strip()

    # Sort employees based on user selection
    if choice == "1":
        sorted_employees = employees

    elif choice == "2":
        sorted_employees = sorted(
            employees, key=lambda employee: employee.salary
        )

    elif choice == "3":
        sorted_employees = sorted(
            employees, key=lambda employee: employee.salary,
            reverse=True
        )

    elif choice == "4":
        sorted_employees = sorted(
            employees, key=lambda employee: employee.employee_age
        )

    elif choice == "5":
        sorted_employees = sorted(
            employees, key=lambda employee: employee.employee_age,
            reverse=True
        )

    elif choice == "6":
        sorted_employees = sorted(
            employees,
            key=lambda employee: employee.employee_department.lower()
        )

    else:
        print("Invalid sorting option. Please try again.")
        return

    # Display the sorted employee records
    print("\n========== Employee List ==========")

    for employee in sorted_employees:
        employee.display_employee()



def update_employee_details():
    print("--------Update Employee---------")
    searched_id = get_valid_int("Enter Employee ID to update: ")
    found = False
    
    for employee in employees:
        if searched_id == employee.employee_id:
            employee.display_employee()
            found = True

            print("\nWhat would you like to update?")
            print("1. Department")
            print("2. Salary")
            print("3. Skills")
            choice = get_non_empty_input("Choice: ")

            if choice == "1":
                new_employee_department      = get_non_empty_input("Enter New Department Name: ")
                employee.employee_department = new_employee_department
                print(f"Department updated for {employee.employee_name}")
            elif choice == "2":
                while True:
                        try:
                            new_salary   = add_salary()
                            employee.salary = new_salary
                            break
                        except ValueError as error:
                            print(f"Invalid input: {error} Please try again.")
                print(f"Salary updated for {employee.employee_name}")

            elif choice == "3":
                new_skills  = add_skills()
                employee.employee_skills =  new_skills
                print(f"Skills updated for {employee.employee_name}")
            
            else:
                print("Invalid choice.\n")

            employee.display_employee()
            save_employees(employees)
            break

    if not found:       
            print("No Employee Found with searched id")


def search_employee():
    print("--------Search Employee---------")
    query = get_non_empty_input("Enter Employee ID or Name to search: ")

    found = False

    if query.isdigit():
        employee_id = int(query)
        for employee in employees:
            if employee_id == employee.employee_id:
                # print("No employees added yet.")
                employee.display_employee()
                found = True
            
    else:
        for employee in employees:
            
def search_employee():
    print("--------Search Employee---------")

    # Check if employees exist
    if not employees:
        print("No employees added yet.")
        return

    # Collect and clean search input
    query = input("Enter Employee ID or Name to search: ").strip()

    # Check for empty input
    if not query:
        print("Please enter an employee ID or name.")
        return

    found = False

    # Search by employee ID
    if query.isdigit():
        employee_id = int(query)

        for employee in employees:
            if employee_id == employee.employee_id:
                employee.display_employee()
                found = True

    # Search by partial name, ignoring capitalization
    else:
        for employee in employees:
            if query.lower() in employee.employee_name.lower():
                employee.display_employee()
                found = True

    # Display message if no employees match
    if not found:
        print("No employees found matching your search.")

            # print("No employees added yet.")
                employee.display_employee()
                found = True

    if not found:       
        print("No Employee Found with searched id or name")


def delete_employee():
    print("--------Delete Employee---------")
    delete_id = get_valid_int("Enter Employee ID to Delete record: ")
    found = False
    
    for employee in employees:
        if delete_id == employee.employee_id:
            employee.display_employee()
            found = True

            confirm = get_non_empty_input("You really want to delete ths record? (y/n)")
            confirm = confirm.lower()

            if confirm == "y":
                employees.remove(employee)
                save_employees(employees)
                print("Record Deleted")
            else: 
                print(f"Deletion Cancelled!")
            break

    if not found:       
            print("No Employee Found with searched id")


def statistics():
    if not employees:
        print("No employees added yet.")
        return

    print("========== Employee Statistics ==========")
    total_employees = len(employees)

    print(f"Total Employees : {total_employees}")

    salaries = [employee.salary for employee in employees]
    # print(f"salaries {salaries}")
    avarage_salary = sum(salaries)/total_employees
    print(f"Average Salary {avarage_salary}")

    highest_salary = max(salaries)
    lowest_salary  = min(salaries)

    print(f"Highest Salary {highest_salary}")
    print(f"Lowest Salary {lowest_salary}")

    print("\nDepartments")
    department_counts = {}

    for emp in employees:
        dept = emp.employee_department
        department_counts[dept] = department_counts.get(dept, 0) + 1

    for dept, count in department_counts.items():
         print(f"  {dept:<20} : {count}")

# Export employee records to a CSV file
def export_employees_csv():

    # Check if employee records exist
    if not employees:
        print("No employees to export.")
        return

    try:
        # Create the CSV file
        with open("employees.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            # Write column headers
            writer.writerow([
                "ID", "Name", "Age",
                "Department", "Salary", "Skills"
            ])

            # Write each employee's information
            for employee in employees:
                writer.writerow([
                    employee.employee_id,
                    employee.employee_name,
                    employee.employee_age,
                    employee.employee_department,
                    employee.salary,
                    ", ".join(employee.employee_skills)
                ])

        print("Employee records successfully exported to employees.csv.")

    except OSError as error:
        print(f"Error exporting employee records: {error}")