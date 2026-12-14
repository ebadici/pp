from employee import Employee


class Manager(Employee):
    mgr_count = 0

    def __init__(self, name, salary, task, position, department, x_val=4):
        super().__init__(name, salary)
        self.task = task
        self.position = position
        self.department = department
        self.x_val = x_val
        self.emp_count = Employee.empCount
        Manager.mgr_count += 1

    def display_employee(self):
        mod = self.x_val % 6
        if mod == 0:
            print("Salary:", self.salary)
        elif mod == 1:
            print("Name:", self.name)
        elif mod == 2:
            print("Department:", self.department)
        elif mod == 3:
            if isinstance(self.task, dict):
                print("Task keys:", list(self.task.keys()))
            else:
                print("Task:", self.task)
        elif mod == 4:
            print("Position:", self.position)
        elif mod == 5:
            if isinstance(self.task, dict):
                print("Task values:", list(self.task.values()))
            else:
                print("Task:", self.task)


def format_department(team_number, team_last_names):
    return "_".join([str(team_number)] + list(team_last_names))


if __name__ == "__main__":
    prenume = "Emil"
    nume = "Bădici"
    X = len(prenume)
    Y = len(nume)

    num_managers = Y // 5
    num_tasks = Y // 6

    emp2 = Employee("Emil Bădici", 6000)
    emp2.emp_count = Employee.empCount

    managers = []
    for i in range(num_managers):
        tasks = {f"task_{j + 1}": "New" for j in range(num_tasks)}
        dept = format_department(team_number=1, team_last_names=["Bădici", "Popescu"])
        mgr = Manager(
            name="Emil Bădici",
            salary=9500,
            task=tasks,
            position="Team Lead",
            department=dept,
            x_val=X,
        )
        managers.append(mgr)

    for emp in (emp2,):
        emp.display_employee()

    for mgr in managers:
        mgr.display_employee()

    print("emp_count Employee:", emp2.emp_count)
    print("emp_count Manager:", managers[0].emp_count)