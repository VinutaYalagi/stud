import sys

def stud_details(name, usn, college_name, city):
    return f"Name:{name}\nUSN:{usn}\ncollege_name:{college_name}\ncity:{city}"

if __name__ == "__main__":
    name = sys.argv[1]
    usn = sys.argv[2]
    college_name = sys.argv[3]
    city = sys.argv[4]

    print("Student details")
    print(stud_details(name, usn, college_name, city))