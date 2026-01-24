student_dict = {}
while True:
    do = input('0. del student \n1. add student \n2. show student dict \n3. to update student \n/. to exit\n')
    if do == '1':
        name = input('enter name: ')
        age = input('enter age: ')

        try:
            age = int(age)
            student_dict[name.lower()] = age
            print('користувача додано')

        except ValueError:
            print("Enter a valid age")

    elif do == '0':
        if student_dict == {}:
            print('student dict is empty')

        else:
            del_name = input('enter name: ')
            student_dict.pop(del_name)


    elif do == '2':
        if student_dict == {}:
            print('student dict empty')
        else:
            for student in student_dict:
                print(student.capitalize(), student_dict[student])

    elif do == '/':
        break

    elif do == '3':
        name = input('enter name: ')
        age = int(input('enter age: '))
        if type(age) == int:
            student_dict[name.lower()] = age

        else:
            print('enter a number age')

    else:
        print('enter a valid input')