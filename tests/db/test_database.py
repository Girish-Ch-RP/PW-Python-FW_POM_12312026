import pytest
import uuid

@pytest.mark.db
def test_db_connection(db_helper):

    result = db_helper.execute_query("SELECT * FROM AutomationTestData order by  CreatedAt")
    print(result)

    assert result is not None

@pytest.mark.db
def test_get_all_employees(db_helper):
    employees= db_helper.fetch_All("SELECT * FROM dbo.Employees")
    assert len(employees) >= 5

@pytest.mark.db
def test_get_all_employee(db_helper):
    employee= db_helper.fetch_one("SELECT * FROM dbo.Employees WHERE EmployeeID= ?",(3,))
    assert employee is not None
    assert employee.EmployeeID == 3



@pytest.mark.db
def test_insert_employee(db_helper):
    row= db_helper.insert("INSERT INTO dbo.Employees (EmployeeName,Department,Salary) VALUES (?,?,?)",("Girish","QA",634873))
    assert row == 1 
    employee= db_helper.fetch_one("SELECT * FROM dbo.Employees WHERE EmployeeName= ?",("Girish",))
    assert employee is not None
  
@pytest.mark.db
def test_update_employee(db_helper):
    employee = db_helper.fetch_one(
        "SELECT TOP 1 EmployeeID FROM dbo.Employees"
    )

    employee_id = employee.EmployeeID

    rows = db_helper.update(
        "UPDATE dbo.Employees SET Salary = ? WHERE EmployeeID = ?",
        (70000, employee_id)
    )

    assert rows == 1

@pytest.mark.db
def test_delete_employee(db_helper):
    name = f"Delete_{uuid.uuid4().hex[:8]}"

    db_helper.insert(
        """
        INSERT INTO dbo.Employees
            (EmployeeName, Department, Salary)
        VALUES (?, ?, ?)
        """,
        (name, "QA", 40000)
    )

    rows = db_helper.delete(
        "DELETE FROM dbo.Employees WHERE EmployeeName = ?",
        (name,)
    )

    assert rows == 1
