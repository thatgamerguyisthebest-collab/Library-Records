books={
"Harry Potter 1":"BGSLIBHP1",
"Harry Potter 2":"BGSLIBHP2",
"Dune":"BGSLIBD",
"Dune Messiah":"BGSLIBDM",
"Children Of Dune":"BGSLIBCOD",
"Diary Of A Wimpy Kid":"BGSLIBDOAWK",
"Percy Jackson 1":"BGSLIBPJ1"
}
def book_availability():
    f=input("Enter Book Name: ")
    if f.title() in books:
        e=input("Enter Book ID: ")
        if e==books[f.title()]:
            print("Status: Available")
def read():
    print("Feature Under Developement")
        
admin={
"ravi":"ravibgs",
"amresh":"amreshbgs"
}
student={
"eshaan":"eshaangwh",
"ojas":"ojasbgs"
}
print("WELCOME TO WORLD LIBRARY")
def user_id():
    return input("Enter Name: ")

while True:
    a = user_id().lower()
    if a in admin:
        while True:
            password = input("Enter Password: ")
            if password == admin[a]:
                print("You have logged in.")
                print("Welcome", a, "!")
                break
            else:
                print("Invalid Password. Try again.")
        break
    elif a in student:
        while True:
            password = input("Enter Password: ")
            if password == student[a]:
                print("You have logged in.")
                print("\nWelcome", a,"!")
                break
            else:
                print("Invalid Password. Try again.")
        break
    else:
        print("Invalid User. Try again.")
while True:
    if a in student:
        print("\nWhat Would you like to do?\nEnter 1 to check availability of book\nEnter 2 to read an e-book\nEnter 3 to pre-borrow a book\nEnter 4 to logout")
        c=int(input("Enter Choice: "))
        choices={
        1:book_availability,
        2:read
        }       
        if c in choices:
            choices[c]()
        elif c==4:
            print("Logging Out.")
            break
        else:
            print("Invalid Input. Try Again")
    else:
        print("\nWhat Would you like to do?\nEnter 1 to check availability of book\nEnter 2 to change availability of a book\nEnter 3 to issue a book\nEnter 4 to logout")
        c=int(input("Enter Choice: "))
        if c in choices:
            choices[c]()
        elif c==4:
            print("Logging Out.")
            break
        else:
            print("Invalid Input. Try Again")
        choices={
        1:book_availability,
        }
