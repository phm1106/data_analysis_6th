# 정수형 (int)
count = 0
age = 27
minus = -3
print("정수형 type 검사:", type(count))

# 실수 (float)
temp = -25.5
height = 173.5
zero = 0.0
print("실수형 type 검사:", type(zero))

# 문자열 (str)
name_a = "센서A"
name_b = "센서B"
empty = ""
space = " "
not_number_1 = "1234"
not_number_2 = "123"
print(not_number_1 + not_number_2)
print("문자형 type 검사:", type(empty))

# 불리언 (bool)
is_ok = True
is_possible = False
# not_bool = true #! 대문자가 아닌 소문자로 시작하면 bool 아님!
string_is_not_bool = "True"  #! 따옴표를 씌우면 bool 아니고 str이다.
print("불리언 type 검사:", type(is_possible))

# bool은 비교 연산의 결과
print(3 > 2)
print("안녕" == "hello")

# 자료형(type) 불일치 케이스
# print(3 + "5") #! 자료형이 일치하지 않으면 연산 불가!
print(3 + 5.0)  # * 정수형과 실수형만 서로 연산 가능

# 실수의 소수점 연산 특이케이스
# * 실수의 소수점 연산은 추가로 처리가 필요함
print(0.1 + 0.2)
