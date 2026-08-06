my_list = [7,6,3,2,8,9,11,3]

max_val = my_list[0]
max_idx = 0
for i in range(1,len(my_list)):
    if my_list[i] > max_val:
        max_val = my_list[i]
        max_idx = i
print(f"Highest element in the list is  {max_val} at the {max_idx} index")