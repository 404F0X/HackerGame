
def interesting(x):
    a = []
    for i in range(10):
            if  x > 1:
                a.append(interesting(x-1))
            else:
                a.append(i)
    return a

print(interesting(100))