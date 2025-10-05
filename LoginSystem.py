# file: login_and_prime.py

# stored username and password
username = "admin"
password = "1234"

# user has 3 tries
for attempt in range(3):
    user = input("Enter username: ")
    pwd = input("Enter password: ")

    if user == username and pwd == password:
        print("Login successful!\n")
        
        n = int(input("Enter a number N: "))
        print(f"Prime numbers between 2 and {n}:")

        for num in range(2, n + 1):
            for i in range(2, num):
                if num % i == 0:
                    break
            else:
                print(num)
        break
    else:
        print("Incorrect username or password.\n")

else:
    print("Account locked.")
