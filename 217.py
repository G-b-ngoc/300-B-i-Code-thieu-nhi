# Đọc số hàng (m) và số cột (n) từ dòng đầu tiên
try:
    m, n = map(int, input().split())

    # Khởi tạo biến để lưu tổng các số chẵn
    tong_chan = 0

    # Lặp qua m hàng
    for _ in range(m):
        # Đọc một hàng, tách các số và chuyển thành list các số nguyên
        # dùng map() để tiết kiệm bộ nhớ, không cần tạo list
        cac_so_trong_hang = map(int, input().split())
        
        # Lặp qua từng số trong hàng vừa đọc
        for num in cac_so_trong_hang:
            # Kiểm tra xem số có phải là số chẵn không
            # (num % 2 == 0) hoạt động đúng cho cả số 0, 
            # số chẵn dương và số chẵn âm (như -4 trong ví dụ)
            if num % 2 == 0:
                # Nếu chẵn, cộng vào tổng
                tong_chan += num

    # Sau khi duyệt hết ma trận, in ra tổng cuối cùng
    print(tong_chan)

except (ValueError, EOFError):
    # Xử lý trường hợp input không hợp lệ hoặc không có input
    print("Input không hợp lệ.")

