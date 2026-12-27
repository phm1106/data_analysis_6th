# 직접 에외 발생시키기
v = float(input("숫자 입력: "))

if not (30 <= v <= 70):
    raise ValueError("정상 범위 밖입니다.")
