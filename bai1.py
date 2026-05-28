# PHÂN TÍCH LỖI
# Câu 1:
# Tuple có 4 phần tử: "SP001", "Áo polo nam", "Size L", 299000
# Câu 2:
# "SP001" nằm ở index 0
# print('"SP001" nằm ở index:', product_info.index("SP001"))
# Câu 3:
# product_info[1] sai vì index 1 là tên sản phẩm
# Câu 4:
# "Áo polo nam" nằm ở index 1
# Câu 5:
# product_info[2] sai vì index 2 là Size L
# Câu 6:
# tuple không có hàm length(), phải dùng len()
# Câu 7:
# tuple không cho sửa trực tiếp phần tử
# Câu 8:
# Muốn cập nhật giá bán phải tạo tuple mới

# SỬA LỖI
product_info = ("SP001", "Áo polo nam", "Size L", 299000)
product_code = product_info[0]
product_name = product_info[1]
product_length = len(product_info)
product_info = (
    product_info[0],
    product_info[1],
    product_info[2],
    279000
)
print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)