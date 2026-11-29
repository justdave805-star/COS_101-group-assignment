# Name: Shunom Obed Adamu
# Course: COS 101
# Matric Number: BHU/26/04/13/0002
# Program to calculate Sum, Mean (Average), Median, and Mode

running = True

while running:
    print("\n===============================")
    print("   BASIC STATISTICS CALCULATOR")
    print("===============================")
    print("1. Sum")
    print("2. Mean (Average)")
    print("3. Median")
    print("4. Mode")
    print("5. Calculate All (Sum, Mean, Median, Mode)")
    print("6. Exit")

    choice = input("\nChoose an option (1-6): ")
    valid_choice = True

    # Option 1: Sum
    if choice == "1":
        print("\nFormula: Sum = x1 + x2 + x3 + ... + xn")
        user_input = input("Enter numbers separated by spaces: ")
        numbers = [float(x) for x in user_input.split()]

        if len(numbers) == 0:
            print("Error: You didn't enter any numbers.")
        else:
            total = 0
            for num in numbers:
                total += num
            print("Sum =", total)

    # Option 2: Mean (Average)
    elif choice == "2":
        print("\nFormula: Mean = (Sum of numbers) / (Total count of numbers)")
        user_input = input("Enter numbers separated by spaces: ")
        numbers = [float(x) for x in user_input.split()]

        if len(numbers) == 0:
            print("Error: You didn't enter any numbers.")
        else:
            total = 0
            for num in numbers:
                total += num
            mean = total / len(numbers)
            print("Mean (Average) =", round(mean, 2))

    # Option 3: Median
    elif choice == "3":
        print("\nFormula: Median = Middle value of sorted data (or average of two middle values)")
        user_input = input("Enter numbers separated by spaces: ")
        numbers = [float(x) for x in user_input.split()]

        if len(numbers) == 0:
            print("Error: You didn't enter any numbers.")
        else:
            sorted_nums = sorted(numbers)
            count = len(sorted_nums)
            mid = count // 2

            if count % 2 == 0:
                median = (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
            else:
                median = sorted_nums[mid]
            print("Median =", median)

    # Option 4: Mode
    elif choice == "4":
        print("\nFormula: Mode = Number(s) that appear most frequently")
        user_input = input("Enter numbers separated by spaces: ")
        numbers = [float(x) for x in user_input.split()]

        if len(numbers) == 0:
            print("Error: You didn't enter any numbers.")
        else:
            frequency = {}
            for num in numbers:
                if num in frequency:
                    frequency[num] += 1
                else:
                    frequency[num] = 1

            max_count = max(frequency.values())
            modes = [num for num, freq in frequency.items() if freq == max_count]

            if max_count == 1:
                print("Mode = No mode (all numbers appear once)")
            else:
                print("Mode =", modes)

    # Option 5: Calculate All
    elif choice == "5":
        print("\nFormulas:")
        print("- Sum = x1 + x2 + x3 + ... + xn")
        print("- Mean = (Sum of numbers) / (Total count of numbers)")
        print("- Median = Middle value of sorted data")
        print("- Mode = Number(s) with highest frequency")

        user_input = input("\nEnter numbers separated by spaces: ")
        numbers = [float(x) for x in user_input.split()]

        if len(numbers) == 0:
            print("Error: You didn't enter any numbers.")
        else:
            # Sum
            total = 0
            for num in numbers:
                total += num

            # Mean
            count = len(numbers)
            mean = total / count

            # Median
            sorted_nums = sorted(numbers)
            mid = count // 2
            if count % 2 == 0:
                median = (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
            else:
                median = sorted_nums[mid]

            # Mode
            frequency = {}
            for num in numbers:
                if num in frequency:
                    frequency[num] += 1
                else:
                    frequency[num] = 1
            max_count = max(frequency.values())
            modes = [num for num, freq in frequency.items() if freq == max_count]

            print("\n--- Results ---")
            print("Sum =", total)
            print("Mean (Average) =", round(mean, 2))
            print("Median =", median)
            if max_count == 1:
                print("Mode = No mode (all numbers appear once)")
            else:
                print("Mode =", modes)

    # Option 6: Exit the program immediately
    elif choice == "6":
        print("Exiting program. Goodbye!")
        running = False
        valid_choice = False

    # Error handling for invalid options
    else:
        print("Error: Invalid option! Please select a number between 1 and 6.")
        valid_choice = False

    # Ask to continue only if a calculation (1-5) was selected
    if valid_choice:
        again = input("\nDo you want to perform another calculation? (yes/no): ").lower()
        if again != "yes" and again != "y":
            print("Exiting program. Goodbye!")
            running = False
