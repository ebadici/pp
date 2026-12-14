import pytest
from employee import Employee
from pb1 import Manager, format_department


def test_format_department():
    assert format_department(1, ["Bădici", "Popescu"]) == "1_Bădici_Popescu"


def test_manager_inheritance_and_counts():
    initial_emp = Employee.empCount
    initial_mgr = Manager.mgr_count

    m = Manager(
        name="Emil Bădici",
        salary=9500,
        task={"task_1": "New"},
        position="Team Lead",
        department="1_Bădici_Popescu",
        x_val=4,
    )

    assert isinstance(m, Employee)
    assert Employee.empCount == initial_emp + 1
    assert Manager.mgr_count == initial_mgr + 1
    assert m.emp_count == Employee.empCount


def test_display_employee_x_mod_6_eq_4(capsys):
    m = Manager(
        name="Emil Bădici",
        salary=9500,
        task={"task_1": "New"},
        position="Team Lead",
        department="1_Bădici_Popescu",
        x_val=4,
    )
    m.display_employee()
    captured = capsys.readouterr()
    assert "Position: Team Lead" in captured.out
    assert "9500" not in captured.out
