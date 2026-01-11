S = int(input("Nhập số tiền cần quy đổi: "))
a = S // 500000
b = (S % 500000) // 200000
c = (S % 1000000) // 100000
d = (S % 10000000) // 50000
e = S % 50000
print(f"{S} VNĐ = {a} tờ 500k VNĐ, {b} tờ 200k VNĐ, {c} tờ 100k VNĐ, {d} tờ 50k VNĐ, số tiền còn lại {e} VNĐ.")