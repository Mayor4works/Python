# USING TRY-EXCEPT BLOCKS

#try:
#    print(5 / 0)
#except ZeroDivisionError:
#    print("You can't divide by zero!")


#print("\nExeptions are interesting")


# USING EXCEPTIONS TO PREVENT CRASHES
print("Give me two numbers, and I'll divide them.")
print("Enter 'q' to quit.")

while True:
    first_number = input("\nFirst number: ")
    if first_number == 'q':
            break
     
    second_number = input("Second number: ")
    if second_number == 'q':
        break

    try:
        answer = int(first_number) / int(second_number)
    except ZeroDivisionError:
        print("You cant't divide by Zero!")
    else:
         print(answer)




