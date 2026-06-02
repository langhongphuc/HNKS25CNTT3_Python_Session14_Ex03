students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def display_students(student):
    count = 1
    for s in student:
        student_id = s['student_id']
        student_name = s['name']
        math = s['math_score']
        eng = s['english_score']

        print(f'{count}. Mã: {student_id:<7} | Tên: {student_name:<15} | Toán: {math:<6} | Anh: {eng:<6}')
        count += 1


def validate_score(score_input):
    check_score = score_input.replace('.', '')

    if check_score.isdigit() == False:
        return False
    
    score = float(score_input)

    if 0 <= score <= 10:
        return True
    else:
        return False
    

def find_student_by_id(student_list, student_id):
    index = 0
    for student in student_list:
        if student_id == student['student_id']:
            return index
        
        index += 1

    return -1
    

def add_student(student_list):
    while True:
        student_id = input('Nhập mã học viên: ').strip().upper()
        check_id = find_student_by_id(student_list, student_id)
        if check_id == -1:
            break
        else:
            print('Mã học viên đã tồn tại, vui lòng nhập mã khác!')

    student_name = input('Nhập tên học viên: ').strip().title()

    while True:
        math = input('Nhập điểm Toán: ').strip()
        if validate_score(math):
            math = float(math)
            break
        else:
            print('Điểm không hợp lệ, phải là số từ 0 đến 10')

    while True:
        eng = input('Nhập điểm Anh: ').strip()
        if validate_score(eng):
            eng = float(eng)
            break
        else:
            print('Điểm không hợp lệ, phải là số từ 0 đến 10')

    new_student = {
        "student_id": student_id,
        "name": student_name,
        "math_score": math,
        "english_score": eng
    }

    student_list.append(new_student)
    print('Thêm học viên thành công!')


def update_score(student_list):
    student_id = input('Nhập mã học viên cần cập nhật: ').strip().upper()
    index = find_student_by_id(student_list, student_id)
    if index == -1:
        print(f'Không tìm thấy học viên mang mã {student_id}!')
        return
    
    while True:
        new_math = input('Nhập điểm Toán mới: ').strip()
        if validate_score(new_math):
            new_math = float(new_math)
            break
        else:
            print('Điểm không hợp lệ, phải là số từ 0 đến 10')

    while True:
        new_eng = input('Nhập điểm Anh mới: ').strip()
        if validate_score(new_eng):
            new_eng = float(new_eng)
            break
        else:
            print('Điểm không hợp lệ, phải là số từ 0 đến 10')

    student_list[index]["math_score"] = new_math
    student_list[index]["math_eng"] = new_eng

    print('Cập nhật điểm thành công')


def get_rank(average_score):
    if average_score >= 8:
        return 'Giỏi'
    elif average_score >= 6.5:
        return 'Khá'
    elif average_score >= 5:
        return 'Trung bình'
    else:
        return 'Yếu'
    

def evaluate_students(student_list):
    for student in student_list:
        average = (student['math_score'] + student['english_score']) / 2

        rank = get_rank(average)

        print(f'Mã: {student['student_id']:<7} | Tên: {student['name']:<15} | ĐTB: {average:<6} | Xếp loại: {rank:<15}')

while True:
    print('''
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
1. Hiển thị danh sách học viên
2. Thêm học viên mới
3. Cập nhật điểm thi theo mã học viên
4. Đánh giá học lực của toàn bộ học viên
5. Thoát chương trình
''')
    choice = input('Bạn chọn: ').strip()

    match choice:
        case '1':
            display_students(students)
        case '2':
            add_student(students)
        case '3':
            update_score(students)
        case '4':
            evaluate_students(students)
        case '5':
            print('Cảm ơn bạn đã sử dụng hệ thống!')
            break
        case _:
            print('Lựa chọn không hợp lệ, vui lòng nhập lại!')
