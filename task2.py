while True:
    print("Welcome to PVR ticket Booking")
    a = int(input("Enter 1.Admin 2.Customer: "))
    if a == 1:
        print("Create Account ")
    else:
        print("Enter your details for log in ")
        b = input("Enter your name: ")
        c = input("Enter an 8-digit password: ")
        if len(c) >= 8:
            if "@" in c or "#" in c or "&" in c:
                if any(ch.isdigit() for ch in c):
                    print("You are successfully logged in")
                else:
                    print("Include numbers in it")
                    continue
            else:
                print("Enter any special character")
                continue
        else:
            print("Enter at least 8 characters")
            continue

        print("\nSelect the movie name")
        d = int(input("Enter 1.Joe  2.Marakuma Nenjam  3.Animal: "))

        print("\nAvailable Seats:\n")
        for row in range(1, 101):
            print(row, end="  ")
            if row % 10 == 0:
                print()
        e = int(input("\nEnter Number of seats you need to book: "))
        seats = []

        while len(seats) < e:
            f = int(input("Enter the number of seat: "))
            if f in seats:
                print("You already selected this seat!")
            else:
                seats.append(f)

        print("\nThe seats you booked are:", seats)
        print("You have successfully booked your tickets")
        print("Thanks for purchasing")

        g = int(input("\nEnter your choice 1.Continue Booking  2.Exit: "))
        if g == 1:
            continue
        else:
            print("Thanks for visiting PVR. Have a great day!")
            break
