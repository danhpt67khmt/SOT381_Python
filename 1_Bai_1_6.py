a = float(input("Nhập cạnh a: "))
b = float(input("Nhập cạnh b: "))
c = float(input("Nhập cạnh c: "))
if a + b > c and a + c > b and b + c > a:
    C = a + b + c
    p = C / 2
    S = (p * (p - a) * (p - b) * (p - c))**0.5
    print(f"Chu vi tam giác là: {C:.2f}")
    print(f"Diện tích tam giác là: {S:.2f}")
else:
    print("Ba cạnh nhập vào không tạo thành tam giác hợp lệ.")