# nó không gom nhóm dữ liệu theo chi nhánh bởi vì nó đang duyệt từng tháng và trong tháng sẽ có các chi nhánh 
# để gom nhóm dữ liệu theo chi nhánh khi chưa học list thì em dùng vòng lặp lồng duyệt doanh thu tháng theo chi nhánh

branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

for branch in range(1, branch_count + 1):
    print(f"chi nhánh: {branch}")
    for month in range(1, month_count + 1):
        revenue = int(input(f"nhập doanh thu chi nhánh {branch}, tháng {month} (đơn vị triệu): "))

        print(f"chi nhánh {branch}, tháng {month}: {revenue} triệu đồng")

    