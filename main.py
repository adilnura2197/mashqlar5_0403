#1
def tekshir(sinf):
    baho = int(input())

    if 90 <= baho <= 100:
        print("A")
    elif 70 <= baho <= 89:
        print("B")
    elif 50 <= baho <= 69:
        print("C")
    else:
        print("Yiqildi")


x = "99"
res = tekshir(x)
print(res)


#2
def oy(kun):
    if kun == 12 or kun == 1 or kun == 2:
        return f"Qish"
    else:
        return f"Qish emas"

x = 3

res = oy(x)
print(res)


#3
def sonlar(a, b):
    if a > b:
        return f"1-son katta"
    else:
        return f"2-son katta yoki teng"

res = sonlar(3, 2)
print(res)
