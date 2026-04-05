#Enumeration

MyList = ["Tom", "Ilay", "Avatiah", "Pinhas"]

# regular way to use for loop
for i in range(len(MyList)):
    name = MyList[i]
    print(name)

# for loop using enumration
for i, name in enumerate(MyList):
    print(f"{name} was number {i}")

# How enumerate creates list:
names = [(0, "Tom"), (1, "Ilay")]