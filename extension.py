name = input("enter the file name:")
part = name.split(".")
if len(part) > 1:
    print("file extension is:",part[-1])
else:
    print("no extension found.")