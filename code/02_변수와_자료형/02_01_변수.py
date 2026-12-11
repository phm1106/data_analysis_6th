# temp 변수에 숫자 25 할당
temp = 25
print("25할당:", temp)
print("temp 글자 출력:", "temp")

# temp 변수에 숫자 30 재할당
temp = 30
print("30재할당:", temp)

# 기존 temp 변수에 숫자 10 더해서 재할당
temp = temp + 10
print("더해서 재할당:", temp)

# 변수 이름 규칙 (영문자, 숫자, 언더바(-)만 사용)
#! 숫자로 시작 금지
# 2temp = 10
#! 중간 공백 불가
# te mp = 10
#! 예약어 변수명으로 사용 불가
# if, for, and 등과 같은 예약어

# 대소문자 구분 필수
temp = 25
Temp = 100
print(temp, Temp)

#! 내장 함수 이름 덮어쓰기 절대 금지!
# print = "넌 이제 못써"
# print(10) # 함수가 문자열이 되어서 더이상 사용하지 못함

# 파이썬에서는 snake_case 사용
sensor_count = 42  # 값의 의미가 드러나는 좋은 이름 짓기!

# * camelCaseIsGodd
# * PascalCaseIsGodd
# * kebab-case-is-good

# 변수에 다른 변수 할당하는 케이스
a = 10
b = a
a = 99
print(b)
print(a)

# 한 줄에 여러 변수 만들기
x, y, z = 10, 20, 30
print(x, y, z)
print(x + z)

# 변수에 주석 달기
temp = 25  # 설비 온도(섭씨)
count = 3  # 센서 개수

print(my_name)
