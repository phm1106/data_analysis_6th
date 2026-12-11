# ? 실습 1
print("=====실습 1=====")
text = "ready"
print(text.upper())

# ? 실습 2
print("=====실습 2=====")
text = "WARNING"
print(text.lower())

# ? 실습 3
print("=====실습 3=====")
text = "kime chul soo"
print(text.title())

# ? 실습 4
print("=====실습 4=====")
text_1 = "Fault"
text_2 = "FAULT"
print(text_1 == text_2)
print(text_1.lower() == text_2.lower())

# ? 실습 5
print("=====실습 5=====")
text_1 = "ABC"
text_2 = "abc"
text_3 = "Abc"
print(text_1.isupper(), text_1.islower())
print(text_2.isupper(), text_2.islower())
print(text_3.isupper(), text_3.islower())

# ? 실습 6
print("=====실습6=====")
file_name = "Sensor_LOG.CSV"
lowered_file_name = file_name.lower()
print(lowered_file_name.startswith("sensor"), lowered_file_name.endswith(".csv"))

# ? 실습 7
print("=====실습 7=====")
text = " 가동중 "
print("[" + text.strip() + "]")

# ? 실습 8
print("=====실습 8=====")
text = " 대기 "
print("[" + text.lstrip() + "]")
print("[" + text.rstrip() + "]")

# ? 실습 9
print("=====실습 9=====")
text = "***경고***"
print(text.strip("*"))

# ? 실습 10
print("=====실습 10=====")
text = "  WARNING "
print(text.strip().lower())

# ? 실습 11
print("=====실습 11=====")
text = "  경보  "
print("[" + text + "]")
print("[" + text.strip() + "]")
