# ? 실습 1번
print("=====실습 1=====")
N = int(input("정수를 입력하시오: "))

for i in range(1, N + 1):
    print(i)

print("---------------")

for i in range(2, N + 1, 2):
    print(i)

print("---------------")

for i in range(N, 0, -1):
    print(i)

# ? 실습 2번
print("=====실습 2=====")
total = 0
for i in range(1, 11):
    total += i
print(f"합: {total}")

# ? 실습 3번
print("=====실습 3=====")
for dan in range(2, 10):
    for su in range(1, 10):
        print(f"{dan} x {su} = {dan * su}")
    print("--------------")

# ? 실습 4번
print("=====실습 4=====")
num_of_measure = int(input("측정 횟수를 입력하시오: "))
count = 0
for i in range(num_of_measure + 1):
    if i > 80:
        count += 1
print(f"초과 개수: {count}")
