#Viết chương trình nhập vào độ dài 2 cạnh( w , h ) của một hình chữ nhật : 0.0<=w, h<=100.0
#Tính và in ra màn hình Chu vi, diện tích hình chữ nhật. Độ chính xác 2 số thập phân.
w=float(input("Nhập chiều dài "))
h=float(input("Nhập chiều rộng "))
if 0.0<=w and h<=100.0:
    Chu_vi=( w + h ) * 2
    Dien_tich= w * h
    print(f"Chu vi hình chữ nhật là {Chu_vi:.2f}")
    print(f"Diện tích hình chữ nhật là {Dien_tich:.2f}")
else:
    print("Giá trị nhập không hợp lệ")