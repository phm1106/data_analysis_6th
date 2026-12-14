# ? 실습 1
print("=====실습 1=====")
text = "설비 정상 가동"
print(text.replace("정상", "점검"))

# ? 실습 2
print("=====실습 2=====")
text = "PUMP A 03"
print(text.split())

# ? 실습 3
print("=====실습 3=====")
text = "a,b,c,d"
print(text.split(","))

# ? 실습 4
print("=====실습 4=====")
print(text.split(",", 1))

# ? 실습 5
print("=====실습 5=====")
text = "2025,01,15"
print("-".join(text.split(",")))

# ? 실습 6
print("=====실습 6=====")
print("2025", "1", "15")
print("2025", "1", "15", sep="-")
print("2025", "1", "15", sep=",")

# ? 실습 7
print("=====실습 7=====")
text = "2025/01/15"
print("-".join(text.split("/")))
print(text.replace("/", "-"))

# ? 실습 8
print("=====실습 8=====")
csv = "1, NORMAL ,25.3"
split_csv = csv.split(",")
print(split_csv[1].strip().lower())
