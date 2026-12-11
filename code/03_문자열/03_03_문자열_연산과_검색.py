# 문자열 연산
# * +는 문자열 이어붙이기
# * *는 문자열 반복
print("안녕" + "하세요")
print("안녕" * 3)
print("hello" == "Hello")
print("hello" != "Hello")

greeting = "안녕하세요! 반갑습니다."
print(len(greeting))
print(len(""))
print(len(" "))

# in / not in 연산자
warning = "WARNING!!!!"
print("WARNING" in warning)
print("경고" in warning)

print("WARNING" not in warning)
print("경고" not in warning)

# count() 메서드
banana = "banana"
print(banana.count("a"))
print(banana.count("z"))

# find(), index() 메서드
email = "hong@company.com"
print(email.find("@"))
print(email.find("c"))
print(email.find("!"))

print(email.index("@"))
print(email.index("c"))
# print(email.index("!")) #! index는 찾지 못하면 Error

# startswith(), endswith() 메서드
eq_code = "EQP-001"
print(eq_code.startswith("EQP"))
print(eq_code.startswith("QQQ"))

print(eq_code.endswith("001"))
print(eq_code.endswith("010"))
