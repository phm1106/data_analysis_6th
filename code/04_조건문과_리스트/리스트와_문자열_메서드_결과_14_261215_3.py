"""
객체를 변형하는 메서드를 사용했을 때,
그 결과가 어떻게 달라지는지
문자열과 리스트를 비교해봅니다.
"""

# * 문자열 (원본 불변)
print("=====문자열=====")
문자열 = "hello world"
대문자_문자열 = 문자열.upper()  # => HELLO WORLD
print(문자열)  # hello world
print(대문자_문자열)  # HELLO WORLD
print(type(대문자_문자열))  # str

# * 리스트 (원본 가변)
print("=====리스트=====")
리스트 = [1, 3, 5, 7, 9]
추가된_리스트 = 리스트.append(11)  # None
print(리스트)  # [1, 3, 5, 7, 9, 11]
print(추가된_리스트)  # None
print(type(추가된_리스트))  # NoneType
