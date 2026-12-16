# range로 반복 횟수 정하기
for i in range(5):
    print(i)

print("-------------------")

# 역순과 다양한 range
for i in range(5, 0, -1):
    print(i)

print("-------------------")

# 반복 범위를 입력으로 정하기
n = int(input("몇 번 반복할까요? "))
for i in range(n):
    print("반복 중...")

print("-------------------")

# 반복 변수 값의 변화 추적
for i in range(3):
    print("현재 i:", i)

print("-------------------")

# 반복 실행 순서와 들여쓰기
for i in range(3):
    print("반복")  # 들여쓰기 안 -> 3번
print("끝")  # 들여쓰기 밖 -> 1번

print("-------------------")

# 누적 변수와 합계 패턴
total = 0
for i in range(1, 6):
    total += i  # total = total + 1
print("최종 합계:", total)

print("-------------------")

# 누적 변수 초기화의 중요성
total = 0  # total=0이 반복 안에 있으면 매번 0으로 되돌아감
for i in range(1, 4):
    total += i
print(total)

print("-------------------")

# 개수 세기 패턴
count = 0
for i in range(1, 11):
    if i > 5:  # 5보다 큰 값만 만족할 때 1 증가
        count += 1
print("개수:", count)

count = 0
for i in [1, 67, 7, 2, 8, 16, 2, 4]:
    if i > 5:
        count += 1
print("5보다 큰 숫자 개수:", count)

print("-------------------")

# 평균 구하기 패턴
total = 0
count = 0
for i in range(1, 6):
    total += i
    count += 1
if count > 0:  # 분모의 count가 0이 될 수 없기 때문
    print("평균:", total / count)

print("-------------------")

# 반복문으로 문자열 채우기
line = ""
for i in range(5):
    line += "*"
print(line)

print("-------------------")

# 반복으로 표와 패턴 출력
# * 3단 배수표 출력
for i in range(1, 6):
    print(f"3 x {i} = {3 * i}")

print("-------------------")

# 중첩 반복의 개념
for dan in range(2, 4):
    for su in range(1, 4):
        print(f"{dan} x {su} = {dan * su}")
    print("---")

print("-------------------")

# enumerate() 활용
num = [1, 67, 7, 2, 8, 16, 2, 4]
enum = enumerate(num)
print(enum)
print(type(enum))

for i in enum:
    print(i)
# (0, 1) (1, 67) ... 이런 식으로 나옴

for i, v in enum:
    print(i, v)
# 0 1  1 67  2 7 ... 이런 식으로 나옴
