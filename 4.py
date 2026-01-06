with open('sample', 'r') as file:
    content = file.read()
    print(content)


#Another method of reading the files

f = open('sample', 'r')
data = f.read()
print(data)
f.close()

