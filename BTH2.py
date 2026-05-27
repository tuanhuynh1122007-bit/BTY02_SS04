# BTH2
# Sự dụng vong lặp chạy đúng 7 lần để yêu cầu người
# Dùng nhập vào doanh thu của từng ngày ( In rõ thông báo từ "Ngày 1" đến ngày 7).
total_revenue = 0
count = 0
for i in range (1,8):
    revenue = int(input(f"Nhập doanh thu ngày{i} "))
    print("------ BÁO CÁO DOANH THU TUẦN RIKKEI STORE-----")
    total_revenue = total_revenue + revenue
    avg_revenue = total_revenue/7 
    if(revenue >= 5000000):
        count+=1
    
  
print(f"Tổng doanh thu trong tuần là{total_revenue}")
print(f"Doanh thu trung bình mỗi ngày là {avg_revenue:.2f}")
print(f"Số ngày dạt doanh thu mục tiêu (>= 5,000,000 VNĐ):{count}")
# .2f để lấy 2 số sau dấu 0
