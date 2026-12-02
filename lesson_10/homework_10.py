"""ДЗ 10.1. Ромбовидне наслідування та Геометрична задача

Завдання 1.
Створіть клас Employee, який має атрибути name та salary.
Далі створіть два класи, Manager та Developer, які успадковуються від Employee.
Клас Manager повинен мати додатковий атрибут department,
а клас Developer — атрибут programming_language.
Тепер створіть клас TeamLead, який успадковується як від Manager, так і від Developer.
Цей клас представляє керівника з команди розробників.
Клас TeamLead повинен мати всі атрибути як Manager (ім'я, зарплата, відділ),
а також атрибути Developer (мова програмування), а також додатковий атрибут team_size,
який вказує на кількість розробників у команді, якою керує керівник.
Напишіть тест, який перевіряє наявність атрибутів з Manager та Developer у класі TeamLead.

Завдання 2.
Створіть абстрактний клас "Фігура" з абстрактними методами для отримання площі та периметру.
Наслідуйте від нього декілька (> 2) інших фігур, та реалізуйте математично вірні
для них методи для площі та периметру.
Властивості по типу "довжина сторони" й т.д. повинні бути приватними,
та ініціалізуватись через конструктор.
Створіть декілька різних об'єктів фігур, та у циклі порахуйте та виведіть
в консоль площу та периметр кожної.
"""

from abc import ABC, abstractmethod
import math


# Task1
class Employee:
    def __init__(self, name, salary, **kwargs):
        super().__init__(**kwargs)
        self.name = name
        self.salary = salary


class Manager(Employee):
    def __init__(self, department, **kwargs):
        super().__init__(**kwargs)
        self.department = department


class Developer(Employee):
    def __init__(self, programming_language, **kwargs):
        super().__init__(**kwargs)
        self.programming_language = programming_language


class TeamLead(Manager, Developer):
    def __init__(self, team_size, **kwargs):
        super().__init__(**kwargs)
        self.team_size = team_size


lead = TeamLead(
    name="Olena",
    salary=5000,
    department="QA",
    programming_language="Python",
    team_size=12,
)
print(lead.__dict__)


def test_team_lead_has_manager_and_developer_attributes():
    lead = TeamLead(
        name="Olena",
        salary=5000,
        department="QA",
        programming_language="Python",
        team_size= 12,
    )

    # атрибути з Employee (через Manager)
    assert hasattr(lead, "name"), "немає name"
    assert hasattr(lead, "salary"), "немає salary"

    # атрибут з Manager
    assert hasattr(lead, "department"), "немає department"

    # атрибут з Developer
    assert hasattr(lead, "programming_language"), "немає programming_language"

    # власний атрибут TeamLead
    assert hasattr(lead, "team_size"), "немає team_size"

    # значення потрапили туди, куди треба
    assert lead.department == "QA"
    assert lead.programming_language == "Python"

    # TeamLead — це і Manager, і Developer
    assert isinstance(lead, Manager)
    assert isinstance(lead, Developer)


test_team_lead_has_manager_and_developer_attributes()
print("Тест TeamLead пройшов")


# Task2

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass


class Square(Shape):
    def __init__(self, side):
        self.__side = side

    def area(self):
        return self.__side * self.__side

    def perimeter(self):
        return 4 * self.__side


class Rectangle(Shape):
    def __init__(self, width, height):
        self.__width = width
        self.__height = height

    def area(self):
        return self.__width * self.__height

    def perimeter(self):
        return 2 * (self.__width + self.__height)


class Circle(Shape):
    def __init__(self, radius):
        self.__radius = radius

    def area(self):
        return math.pi * self.__radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.__radius


shapes = [Square(4), Rectangle(3, 5), Circle(2)]

for shape in shapes:
    print(f"{type(shape).__name__}: площа = {shape.area():.2f}, периметр = {shape.perimeter():.2f}")
