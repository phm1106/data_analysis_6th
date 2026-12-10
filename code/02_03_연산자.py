# 산술연산자
print(7 + 10)
print(7 - 10)
print(7 * 10)
print(7 / 10)
print(7 // 10)
print(7 % 10)
print(7**10)

# 온도 데이터 평균내서 저장
# 64, 83, 71, 77, 69
temp_avg = (64 + 83 + 71 + 77 + 69) / 5
print(temp_avg)
abnormal_temp = 100
print(abnormal_temp - temp_avg)

# 복합 할당 연산자
print("=====score변화=====")
score = 100
score += 10  # * score = score + 10과 완전히 같은 코드
print(score)
score -= 10
print(score)
score *= 100
print(score)
score /= 25
print(score)
score //= 7
print(score)
score %= 5
print(score)
score **= 2
print(score)

# 문자열 반복
print("안녕하세요" * 5)

# 비교연산자
print(5 == 5)
print(5 != 5)
print(5 > 5)
print(5 >= 5)
print(5 < 5)
print(5 <= 5)

print("Apple" == "apple")
print("apple" == "apple")
