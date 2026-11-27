import unittest
from employee_service import EmployeeService
class EmployeeServiceTests(unittest.TestCase):
    def setUp(self):
        self.service = EmployeeService()
    def test_add_employee(self):
        self.service.add_employee(
            "E101",
            "Asha",
            "asha@gmail.com",
            "Engineering",
            50000
        )
        employees = self.service.list_employees()
        self.assertEqual(len(employees), 1)
    def test_duplicate_id(self):
        self.service.add_employee(
            "E101",
            "Asha",
            "asha@gmail.com",
            "Engineering",
            50000
        )
        with self.assertRaises(ValueError):
            self.service.add_employee(
                "E101",
                "Ravi",
                "ravi@gmail.com",
                "Finance",
                60000
            )
    def test_search_employee(self):
        self.service.add_employee(
            "E101",
            "Asha",
            "asha@gmail.com",
            "Engineering",
            50000
        )
        result = self.service.search_employees("asha")
        self.assertEqual(len(result), 1)
    def test_update_department(self):
        self.service.add_employee(
            "E101",
            "Asha",
            "asha@gmail.com",
            "Engineering",
            50000
        )
        updated = self.service.update_department(
            "E101",
            "Platform"
        )
        self.assertEqual(
            updated["department"],
            "Platform"
        )
    def test_delete_employee(self):
        self.service.add_employee(
            "E101",
            "Asha",
            "asha@gmail.com",
            "Engineering",
            50000
        )
        self.assertTrue(
            self.service.delete_employee("E101")
        )
    def test_blank_name(self):
        with self.assertRaises(ValueError):
            self.service.add_employee(
                "E102",
                "",
                "abc@gmail.com",
                "Finance",
                40000
            )
if __name__ == "__main__":
    unittest.main()