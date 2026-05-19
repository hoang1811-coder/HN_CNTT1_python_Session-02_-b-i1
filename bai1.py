# lỗi
# Lỗi logic do điều kiện `heart_rate > 100` đặt trước `heart_rate > 120` nên trường hợp 135 bị phân loại nhầm thành `YELLOW` thay vì `RED`.


# code đúng
heart_rate = 135

if heart_rate > 120:
    level = "RED"
elif heart_rate > 100:
    level = "YELLOW"
elif heart_rate < 60:
    level = "BLUE"
else:
    level = "GREEN"

print(level)