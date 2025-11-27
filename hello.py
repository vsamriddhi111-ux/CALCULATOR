print("----simple calculator----")
n1 = float(input("Enter first no.:"))
n2 = float(input("Enter second no.:"))

print("1. ADD")
print("2. SUB")
print("3. MUL")
print("4. DIV")

choice = int(input("which operation to perform?"))

if choice == 1:
    print("add=", n1 + n2)
elif choice == 2:
    print("sub=", n1 - n2)
elif choice == 3:
    print("mul=", n1 * n2)
elif choice == 4:
    if n2 != 0:
        print("div=",n1/n2)
    else:
        print("division by 0 is not possible")
else:
    print("invalid choice")
    