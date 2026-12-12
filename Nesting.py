# Classroom demo only: hard-coded credentials are not secure authentication.
username = input("enter a username: ")
password = input("enter a password: ")
if(username == "kumrohitraj" and password == "Mansi"):
    print("LOGIN SUCCESSFULLY")
else:
    if(username != "kumrohitraj"):
        print("WRONG USERNAME")
    else:
        print("WRONG PASSWORD")