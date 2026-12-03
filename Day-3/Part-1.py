grid = open("input.txt").readlines()
count = 0
for i in range(len(grid)-1):
  for j in range(len(grid)-1):
    if grid[i][j] != "#":
      continue
    for k in range(j+1,len(grid)):
      if(grid[i][k]!="#"):
        continue
      if (len(grid)-i-1 >= (k-j)) and (grid[i+(k-j)][j] == "#") and (grid[i+(k-j)][k] == "#"):
        count+=1
print(count)