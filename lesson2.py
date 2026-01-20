my_dict = {}
print(my_dict)
my_dict = dict()
print(my_dict)
my_dict = dict(key1=1, key2=2)
print(my_dict)

fruits = {'apple': 1}

fruits['banana'] = 2
print(fruits)
fruits['apple'] = 5
print(fruits)

person = {'name': 'Іван', 'age': 20, 'city': 'Київ'}
keys = person.keys()
print(keys)

values = person.values()
print(values)

for key, value in person.items():
    print(key, value)

grades = {'math': 90, 'physics': 85}

print(grades.get('math'))


if grades.get('chemistry') is None:
    grades['chemistry'] = 90

print(grades)


scores = {90: 'A', 85: 'B', 75: 'C'}

for key, value in scores.items():
    if value == 'B':
        print(key)


students = {'Іван': 90, 'Марія': 85}

students['Петро'] = 78

students['Іван'] = 95

min_score = min(students.values())

for key, value in students.items():
    if value == min_score:
        student_to_remove = key
        break

students.pop(student_to_remove)

print(students)
