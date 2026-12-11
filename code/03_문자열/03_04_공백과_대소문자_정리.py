# 대소문자 조작
status = "Normal"
print("원본:", status)

uppered_status = status.upper()
print("upper:", uppered_status, uppered_status.isupper())
lowered_status = status.lower()
print("lower:", lowered_status, lowered_status.islower())

sentence = "this Apple is delicious."
capitalized_sentence = sentence.capitalize()
print("capitalize:", capitalized_sentence)
titled_sentence = sentence.title()
print("title:", titled_sentence)

# 문자열 공백 처리
status = "   정  상   "
print(status.strip())
print(status.lstrip())
print(status.rstrip())

status_2 = "===정=상==="
print("원본:", status_2)
print("strip:", status_2.strip("="))

# 메서드 체이닝
status = "     NorMal   "
striped_status = status.strip()
lowered_status = striped_status.lower()
print(lowered_status)

trimmed_status = status.strip().lower()
print("메서드 체이닝:", trimmed_status)
