# Name: Shunom Obed Adamu
# Course: COS 101
# Matric No: BHU/26/04/13/0002
# Assignment: Basic Physics Formulas Calculator

running = True

while running:
    print("\n===============================")
    print("   BASIC PHYSICS CALCULATOR")
    print("===============================")
    print("1. Speed")
    print("2. Force")
    print("3. Kinetic Energy")
    print("4. Potential Energy")
    print("5. Ohm's Law (Voltage)")
    print("6. Exit")

    choice = input("\nChoose an option (1-6): ")
    valid_choice = True

    # Option 1: Speed
    if choice == "1":
        print("\nFormula: Speed (v) = Distance (d) / Time (t)")
        distance = float(input("Enter distance (meters): "))
        time = float(input("Enter time (seconds): "))

        if time == 0:
            print("Error: Time cannot be zero.")
        else:
            speed = distance / time
            print("Speed =", round(speed, 2), "m/s")

    # Option 2: Force
    elif choice == "2":
        print("\nFormula: Force (F) = Mass (m) * Acceleration (a)")
        mass = float(input("Enter mass (kg): "))
        acceleration = float(input("Enter acceleration (m/s^2): "))
        force = mass * acceleration
        print("Force =", round(force, 2), "N")

    # Option 3: Kinetic Energy
    elif choice == "3":
        print("\nFormula: Kinetic Energy (KE) = 0.5 * Mass (m) * Velocity (v)^2")
        mass = float(input("Enter mass (kg): "))
        velocity = float(input("Enter velocity (m/s): "))
        ke = 0.5 * mass * (velocity ** 2)
        print("Kinetic Energy =", round(ke, 2), "J")

    # Option 4: Gravitational Potential Energy
    elif choice == "4":
        print("\nFormula: Potential Energy (PE) = Mass (m) * Gravity (g) * Height (h)")
        mass = float(input("Enter mass (kg): "))
        height = float(input("Enter height (meters): "))
        gravity = 9.8
        pe = mass * gravity * height
        print("Potential Energy =", round(pe, 2), "J")

    # Option 5: Ohm's Law
    elif choice == "5":
        print("\nFormula: Voltage (V) = Current (I) * Resistance (R)")
        current = float(input("Enter current (Amps): "))
        resistance = float(input("Enter resistance (Ohms): "))
        voltage = current * resistance
        print("Voltage =", round(voltage, 2), "V")

    # Option 6: Exit the program immediately
    elif choice == "6":
        print("Exiting program. Goodbye!")
        running = False
        valid_choice = False

    # Error handling for invalid options
    else:
        print("Error: Invalid option! Please select a number between 1 and 6.")
        valid_choice = False

    # Ask to continue only if a calculation (1-5) was actually performed
    if valid_choice:
        again = input("\nDo you want to perform another calculation? (yes/no): ").lower()
        if again != "yes" and again != "y":
            print("Exiting program. Goodbye!")
            running = False
