#read from one file and write to the another file.
f = open('text1', 'r')
data = f.read()
print(data)
f.close()

f =  open("sample","w")
f.write(data)
f.close()
