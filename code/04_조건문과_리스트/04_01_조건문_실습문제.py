# # ? 실습 1번
# print("=====실습 1=====")
# age = int(input("나이: "))
# if age >= 19:
#     print(f"성인입니다")
# else:
#     print(f"미성년자입니다")

# # ? 실습 2번
# print("=====실습 2=====")
# temp = int(input("측정 온도: "))
# if temp > 80:
#     print("위험")
# elif temp > 60:
#     print("주의")
# else:
#     print("정상")

# ? 실습 3번
# * 실습 2번에서 60, 61, 80, 81 각각 넣지 전 예상
# * ---> 정상, 주의, 주의, 위험
# * 첫 조건만 >= 80 으로 변경하면
# * 80이 주의에서 위험으로 달라진다.

# ? 실습 4번
# print("=====실습 4=====")
# i_d = "admin"
# password = "1234"
# input_i_d = input("아이디를 입력해주세요: ")
# input_password = input("비밀번호를 입력해주세요: ")
# if (i_d == input_i_d) and (password == input_password):
#     print("로그인 성공")
# else:
#     print("로그인 실패")

# # ? 실습 5번
# print("=====실습 5=====")
# temp = int(input("온도: "))
# vib = float(input("진동: "))
# elect = int(input("전류: "))
# if temp > 80 or vib > 4.0:
#     print("위험: 즉시 정지")
# elif elect > 60 and temp > 70:
#     print("주의: 부하 점검")
# elif vib > 2.5:
#     print("주의: 진동 관찰")
# else:
#     print("정상")

# # ? 실습 6번
# print("=====실습 6=====")
# temp = int(input("온도: "))
# if temp >= 90:
#     print("위험")
# elif temp >= 70:
#     print("주의")
# else:
#     print("정상")

# ? 실습 7번
print("=====실습 7=====")
log = input("로그 한 줄 입력: ").strip().upper()
if log.startswith("ST="):
    if log[3:].strip() == "NORMAL":
        print("정상")
    elif log[3:].strip() == "WARN" or log[3:].strip() == "WARNING":
        print("주의")
    elif log[3:].strip() == "":
        print("미입력")
    else:
        print("미등록")
else:
    print("형식 오류")
