print("How many integers would you like to enter?")
int_num = int(input())
print("Please enter", int_num, "integers.")
int_count = 0
min_int = "none"
while int_count < int_num:
    current_num = int(input())
    if min_int == "none":
        min_int = current_num
        max_int = current_num
    else:
        if current_num < min_int:
            min_int = current_num
        elif current_num > max_int:
            max_int = current_num
    int_count += 1
print("min:", min_int)
print("max:", max_int)