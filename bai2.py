
branch_count = int(input("Nhập vào số lượng chi nhánh "))
class_count = int(input("Nhập vào số lượng lớp học :"))
list_branch = ""

for branch in range (1,branch_count + 1) :
    print(f"\n Chi nhánh : {branch}")
    total_students = 0

    for classroom in range (1,class_count + 1):
        student_count = int(input(f"Nhập vào số học viên của lớp  {classroom} :"))
        total_students += student_count 
    list_branch += f"Chi nhánh {branch} : {total_students} học viên \n"

print(list_branch)