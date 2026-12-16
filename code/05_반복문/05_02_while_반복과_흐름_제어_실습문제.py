# ? 실습 1
print("=====실습 1=====")
gaol_num = 7
input_num = 0

while input_num != gaol_num:
    input_num = int(input("목표값을 맞춰보시오: "))
print("정답입니다!")


# ? 실습 2
print("=====실습 2=====")
is_found = False

for i in range(5):
    input_value = int(input("측정값 입력: "))
    if input_value > 80:
        is_found = True
        break

if is_found:
    print("발견")
else:
    print("없음")
