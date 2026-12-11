# ? 실습 1
print("=====실습 1=====")
phone_num = "01012345678"
print(len(phone_num))

# ? 실습 2
print("=====실습 2=====")
message = "설비 고장 발생"
print("고장" in message)
print("정상" in message)

# ? 실습 3
print("=====실습 3=====")
text = "sensor-01-temp"
print(text.count("-"))

# ? 실습 4
print("=====실습 4=====")
text = "temp_2024"
print(text.find("_"))
print(text.find("a"))

# ? 실습 5
print("=====실습 5=====")
text = "sensor_log.csv"
print(text.startswith("sensor"))
print(text.endswith(".csv"))

# ? 실습 6
print("=====실습 6=====")
label = "WARNING"
print(label == "WARNING")
print(label == "warning")
