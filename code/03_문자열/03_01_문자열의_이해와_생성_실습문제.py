# ? 실습 1
print("=====실습 1=====")
text = """가동 점검표
1. 온도 확인
2. 압력 확인"""
print(text)

# ? 실습 2
print("=====실습 2=====")
code = "PUMP_A"
status = "정상"
date = "2025-01-15"
label = code + " / " + status + " / " + date
print(label)

# ? 실습 3
print("=====실습 3=====")
time = 1200
inspection = "2026-12-10"
message = (
    "설비: "
    + code
    + "\n상태: "
    + status
    + "\n가동: "
    + str(time)
    + "시간\n점검: "
    + inspection
)
print(message)
