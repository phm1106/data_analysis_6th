# f-string 기본 사용법
name = "홍길동"
current_year = 2026
birth_year = 2000
old_message = name + "님은 " + str(current_year - birth_year) + "살입니다."
f_message = f"{name}님은 {current_year - birth_year}살입니다."
print(old_message)
print(f_message)

print(f"{1/3}")
print(f"{1/3:.2f}")
