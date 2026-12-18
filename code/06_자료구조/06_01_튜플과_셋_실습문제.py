# ? 실습 1
print("=====실습 1=====")
sensors = ("모터온도", 78)

print(sensors[0])
print(sensors[1])

name, value = ("모터온도", 78)
print(name, value)

# ? 실습 2
print("=====실습 2=====")
sensors = [
    ("모터온도", 78),
    ("회전속도", 92),
    ("펌프압력", 99),
]

for name, value in sensors:
    print(f"센서이름: {name}, 값: {value}")
    if value > 90:
        print(name, "경고")

# ? 실습 3
print("=====실습 3=====")
sensors = [
    ("모터온도", 78, (5, 10)),
    ("회전속도", 92, (8, 8)),
    ("펌프압력", 99, (2, 9)),
]

target = "- x<=5 센서 목록 -"
for name, value, position in sensors:
    x = position[0]
    if x <= 5:
        target += "\n"
        target += name
print(target)

# ? 4. 셋으로 중복 센서 제거하기
print("=====실습 4=====")
logs = ["S01", "S02", "S01", "S03", "S02"]

unique = set(logs)

sorted_unique = sorted(unique)
print(sorted_unique)
print(f"종류 수: {len(sorted_unique)}")

# ? 5. 두 라인의 센서 구성 비교하기
line_a = {"S01", "S02", "S03", "S05"}
line_b = {"S03", "S04", "S05"}

# ? 6. 두 시점의 이벤트 센서 추적하기
yesterday = {"S01", "S02", "S03"}
today = {"S02", "S03", "S05"}
