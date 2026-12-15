# if
temp = 80
if temp > 80:
    print("온도 주의")
    print("점검")
print("측정 종료")

# else
score = 75
if score >= 60:
    print("합격")
else:
    print("불합격")

# elif
score = 82
if score >= 90:
    print("우수")
elif score >= 70:
    print("보통")
else:
    print("미흡")

# 중첩 if
temp = 78
vib = 3.2
if temp > 60:
    if vib > 3.0:
        print("고온, 고진동")
    else:
        print("고온")
else:
    print("정상")

# match-case
status = "WARNING"
match status:
    case "NORMAL":
        print("정상")
    case "WARN" | "WARNING":
        print("주의")
    case _:
        print("미등록")

# 삼항연산자
temp = 85
status = "위험" if temp > 80 else "정상"
print(status)
