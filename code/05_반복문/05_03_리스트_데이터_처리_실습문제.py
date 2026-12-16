# ? 실습 1
print("=====실습 1=====")
temps = [25, 32, 28, 35, 19, 31, 27]

for t in temps:
    if t >= 30:
        print(f"고온: {t}")

# ? 실습 2
print("=====실습 2=====")
time_list = [3, 8, 12, 6, 10, 4, 9]

for t in time_list:
    if t >= 5 and t <= 10:
        print(t)

# ? 실습 3
print("=====실습 3=====")
temps = [32, 8, 12, 36, 10, 4, 9, 31]
high_sum = 0
count = 0
high_temps = []

for t in temps:
    if t > 30:
        high_sum += t
        count += 1

print(f"{high_temps} -> 합 {high_sum}, 개수 {count}")
print(f"고온 평균: {high_sum / count}")

# ? 실습 4
print("=====실습 4=====")
temps = [25, 32, 28, 35, 27, 31, 24, 33]
temp = []

for t in temps:
    if t > 30:
        temp.append(t)

print(f"{temp} / 개수 {len(temp)}")

# ? 실습 5
print("=====실습 5=====")
celsius_temp = [25, 26, 24, 28, 27]
fahrenheit_temp = []

for t in celsius_temp:
    fahrenheit_temp.append(round(t * 1.8 + 32, 1))

print(fahrenheit_temp)

# ? 실습 6
print("=====실습 6=====")
temps = [25, 32, 28, 35, 27, 31, 24, 33, 29, 36]
total = 0
high_temps = []
high_total = 0

for t in temps:
    total += t
    if t > 30:
        high_temps.append(t)
        high_total += t

print(f"""전체 평균 {total / len(temps)}
고온 개수: {len(high_temps)}
고온 평균: {high_total / len(high_temps)}""")
