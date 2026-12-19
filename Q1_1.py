# Name: Komal Sahu
# Erp: RU-25-10691
# Unit: 1
# Question: 1.1

while True:
    print("\n--- NUMBER THEORY MENU ---")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        n = int(input("Enter a number: "))

        if n <= 1:
            print("Enter a number greater than 1")
            continue

        count = 0
        print("Prime Factors:")

        for i in range(2, n + 1):
            if n % i == 0:
                print(i, end=" ")
                count += 1

        if count == 1:
            print("\nIt is a Prime Number")
        else:
            print("\nIt is not a Prime Number")

    elif choice == '2':
        n = int(input("Enter a number: "))

        if n < 0:
            print("Enter a positive number")
            continue

        temp = n
        total = 0

        while temp > 0:
            digit = temp % 10
            total += digit ** len(str(n))
            temp //= 10

        if total == n:
            print("Armstrong Number")
        else:
            print("Not Armstrong Number")

        if str(n) == str(n)[::-1]:
            print("Palindrome Number")
        else:
            print("Not Palindrome Number")

    elif choice == '3':
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x, y = abs(a), abs(b)

        while y:
            x, y = y, x % y

        gcd = x
        lcm = abs(a * b) // gcd if gcd != 0 else 0

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == '4':
        n = int(input("Enter number of rows: "))

        for i in range(1, n + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == '5':
        pass

    elif choice == '0':
        print("Program Exited")
        break

    else:
        print("Invalid Choice! Try Again")
        continue