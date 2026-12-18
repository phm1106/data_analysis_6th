sensors = {"모터온도": 78, "진동": 0.5}
print(sensors)
print(type(sensors))
empty = {}

print(sensors["모터온도"])
print(sensors["진동"])
# 없는 키는 KeyError

print("-----------------------------------------")

# 새 키 - 값 추가
sensors = {"모터온도": 78}
sensors["펌프"] = 95
sensors["유량"] = 42
print(sensors)

print("-----------------------------------------")

# 수정 - 삭제
sensors = {"모터온도": 78, "펌프압력": 95}
sensors["모터온도"] = 80
del sensors["펌프압력"]
print(sensors)

print("-----------------------------------------")

# get
sensors = {"모터온도": 78}
print(sensors.get("모터온도"))
print(sensors.get("유량"))  #! None
print(sensors.get("유량", 0))  #! 없는 키도 기본값 0으로 안전하게 처리

print("-----------------------------------------")

# in
sensors = {"모터온도": 78, "펌프압력": 95}
print
