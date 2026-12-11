text = "PYTHON"
text_ko = "프로그래밍 언어 파이썬"

# indexing
print("=====indexing=====")
print("첫 번째 인덱스:", text[0])
print("마지막 인덱스:", text[5])
print("음수 인덱스:", text_ko[-1])
# print(text[6]) # ! 인덱스 범위를 벗어나면 IndexError 발생

# slicing
print("=====slicing=====")
# * 시작 인덱스(0)부터 끝 인덱스(4) 직전까지
print(text[0:4])

# * 시작 인덱스를 생략하면 처음(0)부터
print(text[:2])

# * 끝 인덱스를 생략하면 마지막(-1)까지
print(text[3:])

# * 음수 인덱스 (방향성이 아니라 시작(or 끝) 지점을 결정함)
print(text_ko[-3:])
print(text_ko[:-5])

# * step
print(text_ko[0:3:1])
print(text_ko[::3])
print(text_ko[::-1])
