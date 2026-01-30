#1
class Employee:
    def __init__(self, name="", position=""):
        self._name = name
        self._position = position

    def display_info(self):
        print(f"Сотрудник '{self._name}'\nДолжность '{self._position}'")

employee = Employee("arut","начальник туалета")
employee.display_info()
