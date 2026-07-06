pos_int = int(input("Please enter a positive integer: "))
print("The factors of", pos_int, "are:")
count = pos_int
while count > 0:
    current_num = pos_int / count
    if pos_int % count == 0:
        print(int(current_num))
    count -=1