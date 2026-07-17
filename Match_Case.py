color = input("enter color: ")
match color:
    case "Green":
        print("Go")
    case "Yellow":
        print("Look")
    case "Red":
        print("Stop")
    # DEFAULT CASE
    case _:
        print("Wrong Color!")