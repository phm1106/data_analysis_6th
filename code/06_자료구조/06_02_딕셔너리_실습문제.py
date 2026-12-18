# ? 실습 1번
print("=====실습 1=====")
sensors = {"모터온도": 78}

print(sensors["모터온도"])
sensors["압력"] = 88
sensors["모터온도"] = 90
print(sensors)

print(sensors.get("유량", 0))
print("모터온도" in sensors)


# ? 실습 2번
print("=====실습 2=====")
sensors = {"모터온도": 78, "진동": 0.5}
new_data = {"모터온도": 80, "유량": 42}

sensors.update(new_data)
print(f"갱신된 딕셔너리: {sensors}")

del sensors["진동"]
print(f"센서 수: {len(sensors)}")


# ? 실습 3번
print("=====실습 3=====")
sensors = {"모터온도": 78, "압력": 73, "진동": 80}

value_sum = sum(sensors.values())
avg = {value_sum / len(sensors)}
print(f"평균: {avg}")

max_value = 0
max_key = ""
for key, value in sensors.items():
    if value > max_value:
        max_value = value
        max_key = key
print(f"최댓값 센서: {key} {value}")


# ? 실습 4번
print("=====실습 4=====")
name_list = ["온도", "진동", "압력"]
value_list = [78, 0.5, 95]

sensors = dict(zip(name_list, value_list))
print(sensors)

for name, value in sensors.items():
    print(name, value)


# ? 실습 5번
print("=====실습 5=====")
values = {"모터온도": 95, "압력": 88}
limits = {"모터온도": 90, "압력": 90}

over_list = []
for name, value in values.items():
    if value > limits[name]:
        over_list.append(name)
        print(f"경고 센서: {over_list}")


# ? 실습 6번
print("=====실습 6=====")
plant = {
    "1번 모터": {"온도": 78, "상태": "정상"},
    "2번 펌프": {"압력": 95, "상태": "경고"},
}

print(plant["2번 펌프"]["압력"])

for name, inform in plant.items():
    if inform["상태"] == "경고":
        print(f"{name} 점검 필요")


# ? 실습 7번
print("=====실습 7=====")
rows = ["온도,78", "압력,95", "진동,0.5"]

row_keys = []
row_values = []

for i in rows:
    texts = i.split(",")
    row_keys.append(texts[0])
    row_values.append(float(texts[1]))

print(dict(zip(row_keys, row_values)))


# ? 실습 8번
print("=====실습 8=====")
sensors = {"모터온도": 95, "압력": 88}
limits = {"모터온도": 90, "압력": 90}

sum_sensors = sum(sensors.values())
avg = (sum_sensors) / len(sensors)
print(f"평균: {avg}")

dangers = set()
for key, value in sensors.items():
    if value > limits[key]:
        dangers.add(key)

print(f"위험 센서: {sorted(dangers)}")
