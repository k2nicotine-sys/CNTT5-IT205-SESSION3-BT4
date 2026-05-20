print('--- Hệ thống khai báo nhân sự mới ---')
flag = 0
while flag == 0:
    total_employee = int(
        input('Vui lòng nhập số lượng nhân sự mới trong tháng này: ')
    )
    if total_employee <= 0:
        print('[Lỗi] Số lượng không hợp lệ!')
        print('Vui lòng nhập một con số lớn hơn 0.\n')
    else:
        print(f'[Thành công] Đã ghi nhận yêu cầu cấp phát tài sản cho {total_employee} nhân sự mới!')
        print('--- Chương trình kết thúc ---')
        flag = 1
'''
input:
- dữ liệu nhập từ bàn phím
- input() trả về kiểu chuỗi nên cần ép kiểu sang int
xử lý:
- kiểm tra điều kiện
- nếu số <= 0 thì báo lỗi và bắt nhập lại
- nếu số > 0 thì ghi nhận thành công và kết thú
output:
- thông báo lỗi hoặc thông báo thành công
đề xuất giải pháp:
gp1: dùng biến flag
gp2: dùng while Tru
so sánh:
- gp2 ngắn gọn hơn
- gp1 dễ hiểu hơn

chốt:
- chọn gp1 vì dễ đọc và dễ hiểu hơn
'''