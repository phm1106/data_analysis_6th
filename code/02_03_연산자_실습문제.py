# ? 실습 1
print("=====1번=====")
a = 17
b = 5
print(a + b, a - b, a * b, a / b)
print(a // b, a % b, a**b)

# ? 실습 2
print("=====2번=====")
width = 6
length = 8
height = 10

avg = (width + length + height) / 3
print("평균", avg)

area = width * length
print("넓이", area)

volume = width * length * height
print("부피", volume)

# ? 실습 3
print("=====3번=====")
print(77 == 77)
print(77 != 90)
print(50 > 60)
print(50 < 60)
print(50 >= 40)
print(50 <= 40)

# ? 실습 4
print("=====4번=====")
temp = 85
is_temp_ok = 60 <= temp <= 90  # temp >=60 and temp <= 90
print("온도정상", is_temp_ok)

press = 5
is_press_ok = 3 <= press <= 7
print("압력정상", is_press_ok)

print("모두정상", is_temp_ok and is_press_ok)

# ? 실습 5
print("=====5번=====")
stock = 100
print("재고", stock)

stock += 50
print("입고", stock)

stock -= 30
print("출고", stock)

stock += 5
print("반품", stock)

# ? 실습 6
print("=====6번=====")
prod_total = 500
prod_def = 23
rate_def = prod_def / prod_total
print("불량률", rate_def * 100, "%")

time_total = 24
time_oper = 21
rate_oper = time_oper / time_total
print("가동률", rate_oper * 100, "%")

# ? 실습 7
print("=====7번=====")
time = 500  # minute
print(time // 60, "시간", time % 60, "분")
