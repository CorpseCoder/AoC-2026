string = open("input.txt").readlines()

list_of_nums = list(map(int,string.split()))
list_of_unique_nums = list(set(list_of_nums))
ans_arr = sorted(list_of_unique_nums, key=lambda x:list_of_nums.count(x), reverse=True)

print("Answer is:",ans_arr[-1]*ans_arr[-2]*ans_arr[-3])