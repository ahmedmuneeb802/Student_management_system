students = [
    {
        "st_id" : "1",
        "name" : "muneeb ahmed",
        "age" : "23",
        "gender" : "male",
        "course" : "programming funtamentals",
        "phone_number" : "03273652576",
        "email" : "ahmedmuneeb809@gmail.com"
    },
    {
        "st_id" : "2",
        "name" : "anabia ahmed",
        "age" : "23",
        "gender" : "female",
        "course" : "descrete structure",
        "phone_number" : "03273652987",
        "email" : "anabia809@gmail.com"
    },
    {
        "st_id" : "3",
        "name" : "zubia ghullamulah",
        "age" : "22",
        "gender" : "female",
        "course" : "programming funtamentals",
        "phone_number" : "03273656789",
        "email" : "zubiaghullamulah000@gmail.com"
    },

    {
        "st_id" : "4",
        "name" : "hassam ul haq",
        "age" : "22",
        "gender" : "male",
        "course" : "object oriented programming",
        "phone_number" : "03273612345",
        "email" : "hassamshapater90@gmail.com"
    },
    {
        "st_id" : "5",
        "name" : "muneeb ahmed",
        "age" : "23",
        "gender" : "male",
        "course" : "programming funtamentals",
        "phone_number" : "03273652576",
        "email" : "ahmedmuneeb809@gmail.com"
    },
]

# --------------------- add student -------------------------------


def add_student():
    print("/n------------Add new student----------/n")

    st_id = input("Enter student id:").strip()

    for student in students:
        if student["st_id"] == st_id:
            print(f"A student with this roll number {st_id} already exits")
            return

    
    name = input("Enter student name: ").strip()
    age = input("Enter student age: ").strip()
    gender = input("Enter gender: ").strip()
    course = input("Enter course: ").strip()
    Phone_num = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    # single student record in dictionary
    new_student = {
        "st_id" : st_id,
        "name" : name,
        "age" : age,
        "gender" : gender,
        "course" : course,
        "phone_number" : Phone_num,
        "emial": email
    }
    students.append(new_student)
    print(f"student {name} successfully added")

# -------------------------- display student ------------------------------------
def display_student():
    print("\n","-"* 52,"All Students","-"* 52)

    if not students: # check list is empty
        print("No student found.")
        return

    print(f"{'st_id':<10}{'name':<20}{'age':<6}{'gender':<10}{'course':<30}{'phone_number':<15}{'email'}")
    print("-" * 119)

    for student in students:
        print(f"{student['st_id']:<10}{student['name']:<20}{student['age']:<6}{student['gender']:<10}{student['course']:<30}{student['phone_number']:<15}{student['email']}")


# --------------------- search for a student -------------------------------

def search_student():
    print("\n","-"* 40,"Search Students","-"* 40)
    st_id = input("Enter ID to Search student: ").strip()

    for student in students:
        if student["st_id"] == st_id:
            print("Student Found")
            print(f"st_id : {student['st_id']}")
            print(f"name : {student['name']}")
            print(f"age : {student['age']}")
            print(f"gender : {student['gender']}")
            print(f"course : {student['course']}")
            print(f"phone_number : {student['phone_number']}")
            print(f"email : {student['email']}")
            return student

    else:
        print("No Student Found")
        return None


# -------------------- update the student record--------------------
def update_student(): 
    print("\n","-"* 40,"Search Students","-"* 40)
    st_id = input("Enter ID to update student record: ")

    for student in students:
        if student["st_id"] == st_id:
            print("Leave a field blank to keep it unchanged.")

            new_name = input(f"[{student["name"]}]: ").strip()
            new_age = input(f"[{student["age"]}]: ").strip()
            new_gender = input(f"[{student["gender"]}]: ").strip()
            new_course = input(f"[{student["course"]}]: ").strip()
            new_phone_number = input(f"[{student["phone_number"]}]: ").strip()
            new_email = input(f"[{student["email"]}]: ").strip()

            if new_name:
                student["name"] == new_name
            if new_age:
                student["age"] == new_age
            if new_gender:
                student["gender"] == new_gender
            if new_course:
                student["course"] == new_course
            if new_phone_number:
                student["phone_number"] == new_phone_number
            if new_email:
                student["email"] == new_email

            print ("student update sucessfully!")
            return
    print("Nostudent found")

update_student()

           

