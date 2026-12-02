string = open("input.txt").readline()
lines = "roygbv"*len(string)

curr = 0
count = 0

for i in string:
  count += lines.find(i,curr+1) - curr
  curr = lines.find(i,curr+1)

print("Answer is:",count)