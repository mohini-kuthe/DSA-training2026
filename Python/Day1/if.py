# -------------------- SIMPLE IF --------------------

a = int(input("Enter any single digit: "))

if a > 0:
    print("Positive number.")

if a < 0:
    print("Negative number.")

if a == 0:
    print("Zero")


# -------------------- SIMPLE IF-ELSE --------------------

a = input("Enter your day name: ")

if (a == 'MONDAY' or a == 'TUESDAY' or a == 'WEDNESDAY' or
    a == 'THURSDAY' or a == 'FRIDAY' or
    a == 'monday' or a == 'tuesday' or
    a == 'wednesday' or a == 'thursday' or
    a == 'friday'):

    print("Working day.")

else:
    print("Week end")


# -------------------- IF - ELIF - ELSE --------------------

per = 65

if per >= 65:
    print("Grade A")

elif per >= 50 and per < 65:
    print("Grade B")

else:
    print("Fail")

