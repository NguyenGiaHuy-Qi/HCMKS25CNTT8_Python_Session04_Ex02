total = 0
for i in range(1,8):
    revenue = int(input("Nhập doanh thu ngày thứ " + str(i) + ": "))
    total += revenue
print("Tổng doanh thu trong tuần là: ", total)
avr = total / 7
print("Doanh thu trung bình trong tuần là: ", avr)