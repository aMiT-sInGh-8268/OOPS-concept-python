
from django.test import TestCase
from django.urls import reverse
from .models import Employee


class EmployeeModelTest(TestCase):

    def setUp(self):
        self.employee = Employee.objects.create(
            name="Aryan",
            email="aryan@gmail.com",
            department="IT",
            salary=50000
        )

    def test_employee_creation(self):
        self.assertEqual(self.employee.name, "Aryan")

    def test_employee_email(self):
        self.assertEqual(self.employee.email, "aryan@gmail.com")

    def test_employee_department(self):
        self.assertEqual(self.employee.department, "IT")

    def test_employee_salary(self):
        self.assertEqual(float(self.employee.salary), 50000)

    def test_string_representation(self):
        self.assertEqual(str(self.employee), "Aryan")


class EmployeeViewTest(TestCase):

    def setUp(self):
        self.employee = Employee.objects.create(
            name="Amit Singh",
            email="amit@gmail.com",
            department="IT",
            salary=50000
        )

    def test_employee_list_view(self):
        response = self.client.get(reverse("employee_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Amit Singh")
        self.assertTemplateUsed(
            response,
            "employees/employee_list.html"
        )
