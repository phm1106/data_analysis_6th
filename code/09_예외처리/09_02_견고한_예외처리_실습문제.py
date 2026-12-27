# ? 실습 1. 오류가 나도 파일이 닫힐까?
#
# * 검사 파일의 첫 줄을 읽다가 오류가 나면 파일이 닫히는지 확인합니다.
# * 이 실습은 별도 파일에서 실행하세요.
#
# * 1. data/09_ict_inspection.csv를 UTF-8로 열고 파일 객체를 f에 저장하세요.
# * 2. 정수 하나를 입력받아 첫 줄에서 해당 인덱스의 글자를 출력하세요.
# * 3. finally에서 파일을 닫고 f.closed를 출력해 닫혔는지 확인하세요.
# * 4. 인덱스 0과 999를 각각 입력해 두 번 실행하세요.
# * 5. IndexError는 처리하지 말고, 두 실행에서 파일이 닫혔는지 비교하세요.
print("=====실습 1=====")

# num = int(input("정수 입력: "))
# f = open("data/09_ict_inspection.csv", "r", encoding="utf-8")

# try:
#     first = f.readline()
#     print(first[num])
# finally:
#     f.close()
#     print(f"파일 닫힘: {f.closed}")


# ? 실습 2. 검사 파일의 측정값 합계 구하기
#
# * 파일이 없거나 일부 측정값을 읽을 수 없는 날에도 합계를 표시합니다.
#
# * 1. 파일명만 입력받아 data 폴더에서 해당 CSV를 읽으세요.
# * 2. 첫 줄은 헤더입니다. 둘째 줄부터 세 번째 칸인 측정값을 합산하세요.
# * 3. 측정값 칸이 없거나 실수로 바꿀 수 없으면 그 행만 빼세요. 음수는 포함하세요.
# * 4. 파일이 없으면 "파일 없음"을 출력하고 합계는 0.00으로 표시하세요.
# * 5. 아래 두 파일명으로 각각 실행하고 합계를 소수 둘째 자리까지 출력하세요.
# 실행 예시 2회
# 파일명: 09_ict_inspection_dirty.csv
# 합계: 27594.74
#
# 파일명: 09_없는파일.csv
# 파일 없음
# 합계: 0.00
print("=====실습 2=====")

# import csv, os

# file_name = input("파일 이름 입력: ")
# path = os.path.join("data", file_name)
# rows = []
# value_sum = 0

# try:
#     with open(path, "r", encoding="UTF-8") as f:
#         rows = list(csv.reader(f))[1:]
# except FileNotFoundError:
#     print("파일 없음", value_sum)

# for row in rows:
#     try:
#         value_sum += float(row[2])
#     except ValueError:
#         print("이상값 발견", row[2])
#         continue
#
# print(value_sum:.2f)


# ? 실습 3. 합계에서 빠진 검사 기록 확인하기

# * 상황 검사 기록 21건 중 몇 건이 합계에 들어갔고 나머지는 왜 빠졌는지 보고합니다.
# * 01 실습 2의 파일 읽기 부분을 그대로 두고 09_ict_inspection_dirty.csv를 사용하세요.
# * 02 숫자로 바꿀 수 있는 측정값은 음수도 합산하고, 실습 5를 위해 목록에 담으세요.
# * 03 제외 사유를 빈칸, 문자, 측정값 칸 자체가 없는 경우로 구분해 건수를 세세요.
# * 04 전체, 집계, 제외 건수와 합계(소수 둘째 자리), 사유별 제외 건수를 출력하세요.
# * 05 검사ID 9003의 -999는 합계에 들어갈까요? 그 이유를 설명하세요.
# 전체 21건, 집계 17건, 제외 4건, 합계 27594.74
# {'빈칸': 3, '문자': 1, '칸 없음': 0}
print("=====실습 3=====")

import csv

rows = []
value_sum = 0

try:
    with open("data/09_ict_inspection_dirty.csv", "r", encoding="UTF-8") as f:
        rows = list(csv.reader(f))[1:]
except FileNotFoundError:
    print("파일 없음", value_sum)

list_rows = rows  # 실습 5를 위한 목록

aggregation = []
exclusion = []

empty = []
string = []
no_value = []

for row in rows:
    try:
        value_sum += float(row[2])
        aggregation.append(row[2])
    except ValueError:
        exclusion.append(row[2])
        continue
    except IndexError:
        no_value.append(row)
        continue

for i in exclusion:
    if i == "":
        empty.append(i)
    else:
        string.append(i)

print(
    f"전체 {len(list_rows)}건, 집계 {len(aggregation)}건, 제외 {len(exclusion) + len(no_value)}건, 합계 {value_sum:.2f}"
)
print({"빈칸": len(empty), "문자": len(string), "칸 없음": len(no_value)})


# ? 실습 4. 검사 파일 하나가 빠져도 계속 읽기

# * 상황 검사 파일 세 개 중 두 번째 파일이 빠져도 마지막 파일까지 읽어야 합니다.
# * 01 data 폴더에서 아래 파일 세 개를 순서대로 끝까지 읽으세요.
# * 02 첫 파일은 09_ict_inspection.csv, 두 번째는 09_없는파일.csv입니다.
# * 03 세 번째는 09_ict_inspection_dirty.csv입니다. 없는 파일은 만들지 마세요.
# * 04 파일이 없으면 해당 파일명을 알리고 다음 파일을 계속 읽으세요.
# * 05 끝까지 읽은 파일 수를 출력하고 세 번째 파일까지 처리했는지 확인하세요.
# 파일 없음: 09_없는파일.csv
# 읽은 파일: 2개
print("=====실습 4=====")

import os

file_list = ["09_ict_inspection.csv", "09_없는파일.csv", "09_ict_inspection_dirty.csv"]

read_count = 0

for file_name in file_list:
    path = os.path.join("data", file_name)
    try:
        with open(path, "r", encoding="UTF-8") as f:
            f.read()
        read_count += 1
    except FileNotFoundError:
        print(f"파일 없음: {file_name}")
        continue

print(f"읽은 파일: {read_count}개")


# ? 실습 5. 측정 실패 표시가 평균에 미치는 영향

# * 상황 측정 실패를 뜻하는 -999가 평균을 얼마나 바꾸는지 확인합니다.
# * 01 값과 하한, 상한을 받아 범위 안의 값은 실수로 반환하는 함수를 만드세요.
# * 02 변환 실패와 범위 위반은 ValueError로 알리세요. 범위 위반에는 raise를 쓰세요.
# * 03 하한 0, 상한 5000으로 ‘0’, ‘5000’, ‘결측’, ‘-999’, ‘5001’의 통과 여부를 출력하세요.
# * 04 0 이상 5000 이하를 기준으로 실습 3의 측정값을 검증해 실패한 값만 빼세요.
# * 05 검증 전후의 건수와 평균을 출력하세요. 평균은 소수 둘째 자리까지 표시하세요.
# 검증 전 17건, 평균 1623.22
# 검증 후 16건, 평균 1787.11
print("=====실습 5=====")
samples = ["0", "5000", "결축", "-999", "5001"]


def check_value(value, low=0, high=5000):
    f_value = float(value)
    if low <= f_value <= high:
        return f_value
    else:
        raise ValueError("범위 위반")


for sample in samples:
    try:
        sample = check_value(sample)
        print(sample, "통과")
    except ValueError as e:
        print(sample, e)

import csv

rows = []

try:
    with open("data/09_ict_inspection_dirty.csv", "r", encoding="UTF-8") as f:
        rows = list(csv.reader(f))[1:]
except FileNotFoundError:
    print("파일 없음", value_sum)

value_sum = 0
aggregation = []

for row in rows:
    try:
        value_sum += float(row[2])
        aggregation.append(row[2])
    except ValueError:
        continue
    except IndexError:
        continue

after_list = []
fail_list = []
after_sum = 0

for i in aggregation:
    if 0.0 <= float(i) <= 5000.0:
        after_list.append(i)
        after_sum += float(i)
    else:
        fail_list.append(i)

before_avg = value_sum / len(aggregation)
after_avg = after_sum / len(after_list)

print(f"검증 전 {len(aggregation)}건, 평균 {before_avg:.2f}")
print(f"검증 전 {len(after_list)}건, 평균 {after_avg:.2f}")
