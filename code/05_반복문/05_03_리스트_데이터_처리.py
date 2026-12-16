temps = [25, 32, 28, 35, 27]
for t in temps:  # temps의 값을 반복마다 하나씩 t에 할당
    if t > 30:
        print(t, "고온주의")

print("-----------------------------------")

temps = [25, 32, 28, 35, 19]
for t in temps:
    if t > 30:
        print(t, "고온")
    elif t < 20:
        print(t, "저온")

print("-----------------------------------")

temps = [25, 32, 28, 35, 27]
biggest = temps[0]  # 리스트의 첫 값으로 초기화
for t in temps:
    if t > biggest:
        biggest = t
print(biggest)

# biggest 추적
# 반복횟수 biggest
#    0      25
#    1      25
#    2      32
#    3      32
#    4      35
#    5      35

print("-----------------------------------")

temps = [25, 32, 28, 35, 27]
high = []
for t in temps:
    if t > 30:
        high.append(t)
print(high)

print("-----------------------------------")

# 리스트 중첩 케이스
my_list = [23.5, "asdf", True, [23, 23], (2, 3), print]
sensor = [[25, 26], [30, 31]]
print(sensor[0][1])  # 26 하나만 출력
