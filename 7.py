#Create mulitple text files from for loops
for i in range(10):
    filename = f"{i}.txt"
    f =  open(filename,"w")
    f.close()