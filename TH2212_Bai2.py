#Viết chương trình nhập 3 số a, b, c
#In ra màn hình giá trị lớn nhất, nhỏ nhất
#Cách 1
a = float(input("Nhập số a: "))
b = float(input("Nhập số b: "))
c = float(input("Nhập số c: "))
lon_nhat = max(a, b, c)
nho_nhat = min(a, b, c)
print("Giá trị lớn nhất là:", lon_nhat)
print("Giá trị nhỏ nhất là:", nho_nhat)
#Cách 2
max= a
if b>max:
    max=b
if c>max:
    max=c
else:
    max=a
print(f"Giá trị lớn nhất là {max}")
min= a
if b<min:
    min=b
if c<min:
    min=c
else:
    min=a
print(f"Giá trị nhỏ nhất là {min}")
