f =  open("sample","w")
f.write("hello world\n")
f.write("Welcome to file handling in Python\n")
f.close()

f1 = open("sample","a")
f1.write("This is an appended Line.\n")
f1.close()