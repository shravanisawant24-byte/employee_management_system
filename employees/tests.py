#tests.py
from django.test import TestCase
from .models import Employee

class EmployeeModelTest(TestCase):

    def setUp(self):
        self.employee = Employee.objects.create(
            name = "Star",
            email = "solarsystem2@gmail.com",
            department = "Astronomy",
            salary=100000
        )

    def test_employee_creation(self):
        self.assertEqual(self.employee.name, "Star" )

    def test_employee_email(self):
        self.assertEqual(self.employee.email, "solarsystem2@gmail.com")

    def test_employee_department(self):
        self.assertEqual(self.employee.department, "Astronomy")

    def test_employee_salary(self):
        self.assertEqual(float(self.employee.salary), 100000)

    def test_string_representation(self):
        self.assertEqual(str(self.employee), "Star")        
book_management_system
fields: book name, author, publisher and year