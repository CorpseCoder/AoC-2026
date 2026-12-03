grid = open("input.txt").readlines()
count = 0
for i in range(len(grid)-1):
  for j in range(len(grid)-1):
    if grid[i][j] != "#":
      continue
    for k in range(j+1,len(grid)):
      rot = 1
      while(i+(k-j+rot) < len(grid) and rot <= j):
        length = (k-j+rot+1)
        if(grid[i+rot][k] == "#") and (grid[i+length-1][k-rot] == "#") and (grid[i+length-1-rot][j-rot] == "#"):
          count+=1
        rot+=1
      if(grid[i][k] == "#"):
        if(len(grid)-i-1 >= (k-j)) and (grid[i+(k-j)][j] == "#") and (grid[i+(k-j)][k] == "#"):
          count+=1
print(count)