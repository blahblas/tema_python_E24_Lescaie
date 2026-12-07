class Employee:
    """Common base class for all employees"""
    empCount = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {}  # dict with task_name:status
        Employee.empCount += 1

    def display_emp_count(self):
        "Displays the number of employees"
        print(f"Total number of employee(s) is {Employee.empCount}")

    def display_employee(self):
        print("Name : ", self.name, ", Salary: ", self.salary)

    def __del__(self):
        Employee.empCount -= 1

    def update_salary(self, new_salary):
        self.salary = new_salary

    def modify_task(self, task_name, status="New"):
        self.tasks[task_name] = status

    def display_task(self, status):
        print(f"Taskuri cu statusul {status}")
        for name in self.tasks.keys():
            if self.tasks[name] == status:
                print(name)


class Manager(Employee):
    """Subclass of Employee representing a manager"""
    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.position = position
        self.department = department
        self.tasks = task
        Manager.mgr_count += 1

    # X = 7 -> X % 6 == 1: afisam doar numele angajatului
    def display_employee(self):
        print("Name : ", self.name)


X = 7
Y = 7

emp1 = Employee("Alin", "5000")
emp2 = Employee("esteban","20000")

managers = []
for i in range(Y // 5):  # 7 // 5 = 1
    mgr = Manager(
        name=f"Manager_{i + 1}",
        salary="9000",
        task={f"Task_{j + 1}": "New" for j in range(Y // 6)},  # 7 // 6 = 1
        position="Dev",
        department="E24_Lescaie",
    )
    managers.append(mgr)

for mgr in managers:
    mgr.display_employee()

emp1.display_employee()
emp2.display_employee()

# In employee.py atributul este numit 'empCount'
print("Employee empCount:", emp1.empCount)
print("Manager empCount:", managers[0].empCount)