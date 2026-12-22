# ? 실습 1. import 세 방식으로 모듈 가져오기

# * math 모듈의 sqrt(16)과 ceil(4.2)를 다음 세 방식으로 호출하세요.

# * 1. import로 모듈 전체를 가져와 모듈명을 붙여 호출하세요.
# * 2. from ... import로 두 함수만 가져와 모듈명 없이 호출하세요.
# * 3. import ... as로 모듈에 별명을 붙이고 그 별명으로 호출하세요.
# * 4. 각 방식의 결과를 한 줄씩 출력하고 세 결과가 같은지 확인하세요.
print("=====실습 1=====")

import math

result_1 = math.sqrt(16)
result_2 = math.ceil(4.2)
print(result_1, result_2)


from math import sqrt, ceil

result_1 = sqrt(16)
result_2 = ceil(4.2)
print(result_1, result_2)


import math as i

result_1 = i.sqrt(16)
result_2 = i.ceil(4.2)
print(result_1, result_2)


# ? 실습 2. 표준 라이브러리로 센서값 만들기

# * 1. random과 math 모듈을 가져오세요.
# * 2. randint로 1 이상 100 이하의 무작위 정수 하나를 만들어 출력하세요.
# * 3. math 모듈로 방금 만든 정수의 제곱근을 구해 출력하세요.
# * 4. 여러 번 실행해 센서값과 제곱근이 어떻게 달라지는지 확인하세요.
print("=====실습 2=====")

import random, math

num = random.randint(1, 100)
print(num)

result = math.sqrt(num)
print(result)


# ? 실습 3. os로 폴더 목록 살펴보기

# * 1. os 모듈을 가져오세요.
# * 2. getcwd로 현재 작업 폴더의 경로를 출력하세요.
# * 3. listdir로 data 폴더의 항목 목록을 가져와 변수에 저장하세요.
# * 4. for문으로 모든 항목의 이름을 하나씩 출력하세요.
# *    이어서 이름이 .csv로 끝나는 항목만 다시 출력하세요.
print("=====실습 3=====")

import os

files = os.getcwd()
print(files)

files = os.listdir("data")
for file in files:
    print(file)

files = os.listdir("data")
for file in files:
    if file.endswith(".csv"):
        print(file)


# ? 실습 4. os로 파일 존재 확인하기

# * 1. os 모듈을 가져오세요.
# * 2. os.path.join으로 폴더명 "data"와 파일명 "08_press.csv"를 연결하세요.
# * 3. os.path.exists로 해당 경로가 존재하는지 확인하고 결과를 출력하세요.
# * 4. if문으로 결과에 따라 "파일 있음" 또는 "파일 없음"을 출력하세요.
print("=====실습 4=====")

import os

path_join = os.path.join("data", "08_press.csv")
path_exists = os.path.exists(path_join)
print(path_exists)

if path_exists == True:
    print("파일 있음")
else:
    print("파일 없음")


# ? 실습 5. datetime으로 점검 기록 남기기

# * 1. os와 datetime 모듈을 가져오세요.
# * 2. listdir로 data 폴더의 전체 항목 수를 구하세요.
# * 3. datetime.datetime.now()로 현재 시각을 구해 변수에 저장하세요.
# * 4. f-string으로 항목 수와 점검 시각을 한 줄에 출력하세요.
print("=====실습 5=====")

import os, datetime as dt

files_total = len(os.listdir("data"))

now = dt.datetime.now()

print(f"항목 {files_total}개, 점검 시작 {now}")


# ? 실습 6. 폴더에서 csv 파일만 골라내기

# * 1. os 모듈을 가져오고 listdir로 data 폴더의 목록을 구하세요.
# * 2. 빈 리스트를 만들고 for문과 if문으로 .csv로 끝나는 이름만 모으세요.
# * 3. 모은 파일마다 os.path.join으로 폴더명과 파일명을 연결하세요.
# * 4. 첫 줄에 [CSV]를 출력하고, 다음 줄부터 각 경로 앞에 -를 붙여 출력하세요.
print("=====실습 6=====")

# 방법 1
import os

files = os.listdir("data")

csv_list = []
for file in files:
    if file.endswith(".csv"):
        csv_list.append(file)

print("[CSV]")
for csv in csv_list:
    path = os.path.join("data", file)
    print(f" - {path}")

# 방법 2
import os

files = os.listdir("data")

print("[CSV]")
for file in files:
    if file.endswith(".csv"):
        path = os.path.join("data", file)
        print(f" - {path}")
