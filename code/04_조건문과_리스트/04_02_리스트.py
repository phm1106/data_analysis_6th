# 리스트 생성
temps = [25, 26, 24, 28, 27]

# 리스트에는 다양한 객체들을 넣을 수 있다.
examples = [25, "펌프", [26, 28], (12, 34), {"상태": "정상"}, print]
print(examples)

# 리스트의 길이
empty = []
print(len(temps), len(examples), len(empty))

# 인덱스와 슬라이싱
print(temps[0])
print(temps[2])
print(temps[-2])
# print(temps[5]) #! 범위를 벗어난 인덱스는 에러

# [25, 26, 24, 28, 27]
print(temps[1:4])
print(temps[:3])
print(temps[2:])
print(temps[:])
print(temps[1:-1])
print(temps[1:4:2])

# 리스트 값 바꾸기
temps[2] = 99
print(temps)

# in (값이 들어있는 지 확인)
print(99 in temps)

# append() 맨 뒤에 값 추가
temps = [25, 26, 24]
temps.append(28)
temps.append(27)
print(temps)

# insert() 원하는 위치에 값 삽입
temps.insert(3, 99)
print(temps)

# extend() 리스트 이어붙이기
temps_2 = [34, 12, 56, 40]
temps.extend(temps_2)
print(temps)

list_1 = [4, 3, 5, 4]
list_2 = [5, 8]
list_1.append(list_2)
print("append", list_1)  #! 리스트가 하나의 값으로 리스트 안에 들어간다.

list_1 = [4, 3, 5, 4]
list_1.extend(list_2)
print("extend", list_1)

# * print()에 .append/.extend 붙인 변수를 바로 넣으면 안됨! None으로 나옴.
# * .append/.extend 는 값을 변환하는 함수가 아니라 리스트를 변경하는 명령어이다.

# remove() 해당되는 첫 번째 값을 제거
machines = ["펌프", "모터", "압축기", "모터"]
machines.remove("모터")
print(machines)

# pop() 인덱스로 꺼내기
temps = [25, 26, 24, 28, 27]
popped = temps.pop(2)
print(popped)
print(temps)

# 리스트 원소 삭제하기
temps = [25, 26, 24, 28, 27]
del temps[2]
print(temps)
del temps[2:]
print(temps)

# sort() 오름차순 정리
temps = [25, 26, 24, 28, 27]
temps.sort()
print(temps)
temps.sort(reverse=True)
print(temps)

# reverse
temps = [25, 26, 24, 28, 27]
temps.reverse()
print(temps)

# count() 값이 몇 개 들어있는지
results = ["정상", "이상", "정상", "정상", "이상"]
print(results.count("정상"))

# index() 찾는 값이 처음 나오는 인덱스
print(results.index("이상"))
