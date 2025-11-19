import csv
import os
import Quiz_logic

students_db = {}
logged_user = ''
logged_flag = False
def loadstud():
    global students_db
    if not os.path.exists("students.csv"):
        return
    with open("students.csv", newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            students_db[row['enrollmentno']] = row

def savestud():
    with open("students.csv", "w", newline='') as f:
        fieldnames= ['enrollmentno','password','name', 'branch','year','email']
        writer=csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for enrollmentno, info in students_db.items():
            writer.writerow(info)
def register():
    global students_db
    print("\n:::Registration:::")
    enrollno =input("Enter enrollmentno: ").strip()
    if enrollno in students_db:
        print("enrollment no already exists")
        return
    password = input("Enter password: ").strip()
    name = input("Enter full name: ").strip()
    branch = input("Enter branch: ").strip()
    year = input("Enter year: ").strip()
    email = input("Enter email: ").strip()
    students_db[enrollno] = {'enrollmentno': enrollno,'password': password,'name': name,'branch': branch,'year': year,'email': email}
    savestud()
    print("Registration successful! Data saved to CSV file.")

def login():
    global logged_flag, logged_user
    print("\n::Login::")
    enrollmentno =input("Enter enrollmentno: ").strip()
    password= input("Enter password: ").strip()
    if enrollmentno in students_db and students_db[enrollmentno]['password'] == password:
        logged_flag =True
        logged_user= enrollmentno
        print(f"Welcome, {students_db[enrollmentno]['name']}!")
    else:
        print("Invalid credentials.")


def showprof():
    global logged_user, logged_flag
    if not logged_flag:
        print("Please login first.")
        return
    print("\nProfile")
    current_user = students_db[logged_user]
    for key, value in current_user.items():
        if key !='password':
            print(f"{key.capitalize()}: {value}")
def update_profile():
    global logged_user, logged_flag
    if not logged_flag:
        print("Please login first.")
        return
    print("\n::Update Profile::")
    current_user = students_db[logged_user]
    name =input("Enter new name(press enter to skip): ").strip()
    branch =input("Enter new branch (Press enter to skip): ").strip()
    year= input("Enter new year (Press enter to skip): ").strip()
    email =input("Enter new email (Press enter to skip): ").strip()
    if name:
        current_user['name'] =name
    if branch:
        current_user['branch']= branch
    if year:
        current_user['year'] =year
    if email:
        current_user['email']= email
    savestud()
    print("Profile updated successfully")

def logout():
    global logged_flag, logged_user
    if logged_flag:
        print(f"{logged_user} successfully logged out!!!!!!!!!!")
        logged_flag= False
        logged_user= ''
    else:
        print("Please login first!!!!")

def main():
    loadstud()

    while True:
        print("\n#####MAIN MENU#####")
        print("1. Register")
        print("2. Login")
        print("3. Show Profile")
        print("4. Update Profile")
        print("5. Attempt Quiz")
        print("6. View Scores")
        print("7. Logout")
        print("8. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            register()
        elif choice == '2':
            login()
        elif choice == '3':
            showprof()
        elif choice == '4':
            update_profile()
        elif choice == '5':
            if not logged_flag:
                print("Please login first.")
                continue
            print("\nAvailable Quiz:")
            print("1. DBMS Quiz\n2. DSA Quiz\n3. PYTHON Quiz")
            type = input("Choose the quiz you want to attempt (1/2/3): ").strip()

            if type=='1':
                Quiz_logic.take_quiz("DBMS Quiz.txt", students_db[logged_user]['enrollmentno'])
            elif type== '2':
                Quiz_logic.take_quiz("DSA Quiz.txt", students_db[logged_user]['enrollmentno'])
            elif type =='3':
                Quiz_logic.take_quiz("python.txt", students_db[logged_user]['enrollmentno'])
            else:
                print("Invalid category.")

        elif choice =='6':
            Quiz_logic.view_scores()
        elif choice== '7':
            logout()
        elif choice =='8':
            print("Exited")
            break
        else:
            print("Invalid choice.")
if __name__ == "__main__":
    main()
