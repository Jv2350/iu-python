mylist = []
n = int(input("Enter a no. of values: "))

print("Enter values and its type(int, float, str): ")

for i in range(1, n + 1):
    dt = input("Enter type: ")
    match dt:
        case "int":
            mylist.append(int(input()))
        case "float":
            mylist.append(float(input()))
        case "str":
            mylist.append(input())

print(mylist)
