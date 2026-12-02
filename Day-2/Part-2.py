string = open("input.txt").readline()

print((6*(string.count("r")))+(6*(string.count("v")-1))+(6*(string.count("b")-1))+(6*(string.count("g")-1))+(6*(string.count("y")-1))+(6*(string.count("o")-1))+25)

#25 is the total of the jump distance (r->v, v->b, and so on...)