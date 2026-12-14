# ? 실습 1
print("=====실습 1=====")
code = "PUMP_A"
temp = "87도"
text = f"설비 {code}, 온도 {temp}"
print(text)

# ? 실습 2
print("=====실습 2=====")
a = 90
b = 91
c = 80
avg = f"평균 {(a+b+c)/3}"
print(avg)

# ? 실습 3
print("=====실습 3=====")
number = 87.456
print(f"{number:.1f}")
print(f"{number:.2f}")

# ? 실습 4
print("=====실습 4=====")
text = "  5 , sensor_2 , WARNING , 0.78912  "
text_2 = text.strip().split(" , ")
print(f"[센서 {text_2[1]}] 상태 {text_2[2]}, 측정값 {float(text_2[3]):.2f}")
