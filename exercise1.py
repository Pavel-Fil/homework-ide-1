class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return 'ошибка'
        if course not in lecturer.courses_attached:
            return ('ошибка')
        if course not in self.courses_in_progress:
            return 'ошибка'
        if not (1 <= grade <= 10):
            return 'ошибка'

        if course in lecturer.grades:
            lecturer.grades[course].append(grade)
        else:
            lecturer.grades[course] = [grade]
        return None

    def get_average_grade(self):
        all_grades = []
        for grade_list in self.grades.values():
            all_grades.extend(grade_list)
        if not all_grades:
            return 0
        return round(sum(all_grades) / len(all_grades), 1)

    def __str__(self):
        avg = self.get_average_grade()
        courses_in_progress = ', '.join(self.courses_in_progress)
        finished_courses = ', '.join(self.finished_courses)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg}\n"
                f"Курсы в процессе изучения: {courses_in_progress}\n"
                f"Завершенные курсы: {finished_courses}")

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() < other.get_average_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() <= other.get_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() > other.get_average_grade()

    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() >= other.get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() == other.get_average_grade()

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def get_average_grade(self):
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        if not all_grades:
            return 0
        return round(sum(all_grades) / len(all_grades), 1)

    def __str__(self):
        avg = self.get_average_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg}")

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() < other.get_average_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() <= other.get_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() > other.get_average_grade()

    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() >= other.get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() == other.get_average_grade()

class Reviewer(Mentor):
    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"

def average_student_grade(students_list, course_name):
    all_grades = []
    for student in students_list:
        if course_name in student.grades:
            all_grades.extend(student.grades[course_name])
    if not all_grades:
        return 0
    return round(sum(all_grades) / len(all_grades), 1)

def average_lecturer_grade(lecturers_list, course_name):
    all_grades = []
    for lecturer in lecturers_list:
        if course_name in lecturer.grades:
            all_grades.extend(lecturer.grades[course_name])
    if not all_grades:
        return 0
    return round(sum(all_grades) / len(all_grades), 1)

if __name__ == "__main__":
    # Создаём 2 экземпляра Reviewer
    reviewer1 = Reviewer("Анна", "Иванова")
    reviewer2 = Reviewer("Максим", "Соколов")
    reviewer1.courses_attached = ["Python", "Git"]
    reviewer2.courses_attached = ["Python", "Java"]

    # Создаём 2 экземпляра Lecturer
    lecturer1 = Lecturer("Ольга", "Смирнова")
    lecturer2 = Lecturer("Дмитрий", "Кузнецов")
    lecturer1.courses_attached = ["Python", "Git"]
    lecturer2.courses_attached = ["Python", "Java"]

    # Создаём 2 экземпляра Student
    student1 = Student("Елена", "Петрова", "Ж")
    student2 = Student("Игорь", "Васильев", "М")
    student1.courses_in_progress = ["Python", "Git"]
    student1.finished_courses = ["Введение в программирование"]
    student2.courses_in_progress = ["Python", "Java"]
    student2.finished_courses = ["Основы алгоритмов"]

    # Проверяющие выставляют оценки за ДЗ
    reviewer1.rate_hw(student1, "Python", 9)
    reviewer1.rate_hw(student1, "Python", 10)
    reviewer1.rate_hw(student1, "Git", 8)
    reviewer2.rate_hw(student2, "Python", 7)
    reviewer2.rate_hw(student2, "Java", 9)

    # Студенты оценивают лекции
    student1.rate_lecture(lecturer1, "Python", 10)
    student1.rate_lecture(lecturer1, "Git", 8)
    student2.rate_lecture(lecturer2, "Python", 9)
    student2.rate_lecture(lecturer2, "Java", 10)

    # Демонстрация __str__
    print("=== Вывод информации об объектах ===")
    print(reviewer1)
    print()
    print(reviewer2)
    print()
    print(lecturer1)
    print()
    print(lecturer2)
    print()
    print(student1)
    print()
    print(student2)
    print()

    # Сравнение студентов по средней оценке
    print("=== Сравнение студентов ===")
    print(f"{student1.name} {student1.surname}: {student1.get_average_grade()}")
    print(f"{student2.name} {student2.surname}: {student2.get_average_grade()}")
    print(f"Student1 > Student2: {student1 > student2}")
    print(f"Student1 < Student2: {student1 < student2}")

    # Сравнение лекторов
    print("\n=== Сравнение лекторов ===")
    print(f"{lecturer1.name} {lecturer1.surname}: {lecturer1.get_average_grade()}")
    print(f"{lecturer2.name} {lecturer2.surname}: {lecturer2.get_average_grade()}")
    print(f"Lecturer1 > Lecturer2: {lecturer1 > lecturer2}")
    print(f"Lecturer1 < Lecturer2: {lecturer1 < lecturer2}")

    # Функции подсчёта средних по курсу
    print("\n=== Средние оценки по курсам ===")
    students_python = [student1, student2]
    lecturers_python = [lecturer1, lecturer2]
    print(f"Средняя оценка за ДЗ по курсу Python: {average_student_grade(students_python, 'Python')}")
    print(f"Средняя оценка за лекции по курсу Python: {average_lecturer_grade(lecturers_python, 'Python')}")
    print(f"Средняя оценка за ДЗ по курсу Git: {average_student_grade(students_python, 'Git')}")
    print(f"Средняя оценка за лекции по курсу Git: {average_lecturer_grade(lecturers_python, 'Git')}")

best_student = Student('Ruoy', 'Eman', 'your_gender')
best_student.courses_in_progress += ['Python']

cool_mentor = Mentor('Some', 'Buddy')
cool_mentor.courses_attached += ['Python']

cool_mentor.rate_hw(best_student, 'Python', 10)
cool_mentor.rate_hw(best_student, 'Python', 10)
cool_mentor.rate_hw(best_student, 'Python', 10)

print(best_student.grades)

# Проверка первого задания

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor)) # True
print(isinstance(reviewer, Mentor)) # True
print(lecturer.courses_attached)    # []
print(reviewer.courses_attached)    # []

# Проверка второго задания

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))  # None
print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))  # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка

print(lecturer.grades)  # {'Python': [7]}

# Проверка третьего задания

print("\n--- Проверка __str__ ---")
print(reviewer)
print(lecturer)
print(student)

print("\n--- Сравнение студентов ---")
student2 = Student('John', 'Doe', 'M')
student2.courses_in_progress += ['Python']
student2.grades['Python'] = [9, 10, 8]
print(f"{student.name} средний балл: {student.get_average_grade()}")
print(f"{student2.name} средний балл: {student2.get_average_grade()}")
print(student > student2)   # False (10.0 > 9.0? Нет)
print(student < student2)   # True  (10.0 < 9.0? Нет, будет False)

print("\n--- Сравнение лекторов ---")
lecturer2 = Lecturer('Petr', 'Petrov')
lecturer2.courses_attached += ['Python']
lecturer2.grades['Python'] = [8, 9, 10]
print(f"{lecturer.name} средний балл: {lecturer.get_average_grade()}")
print(f"{lecturer2.name} средний балл: {lecturer2.get_average_grade()}")
print(lecturer < lecturer2)   # True (7.0 < 9.0)
print(lecturer > lecturer2)   # False