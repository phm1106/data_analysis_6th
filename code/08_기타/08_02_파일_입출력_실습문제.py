# ? 실습 1. open으로 파일 읽기
#
# * 1. open으로 data/08_press.csv를 읽기 모드("r"), utf-8로 여세요.
# * 2. read로 파일 전체를 읽어 출력한 뒤 close로 파일을 닫으세요.
# * 3. 같은 파일을 다시 열어 readlines로 읽고 결과를 출력하세요.
# * 4. 두 결과의 차이를 비교하고 close로 파일을 닫으세요.
print("=====실습 1======")

file = open("data/08_press.csv", "r", encoding="utf-8")
print("==read==\n", file.read())
file.close()

file = open("data/08_press.csv", "r", encoding="utf-8")
print("==readlines==\n", file.readlines())
file.close()


# ? 실습 2. with open으로 파일에 쓰기
#
# * 1. with open으로 08_out.txt를 쓰기 모드("w"), utf-8로 여세요.
# * 2. write로 "프레스 점검 시작"과 "이상 없음"을 차례로 쓰세요.
# *    각 문장 끝에는 줄바꿈 기호(\n)를 넣으세요.
# * 3. with 블록을 끝내 파일이 자동으로 닫히도록 하세요.
# * 4. 파일을 읽기 모드("r")로 다시 열어 저장한 내용을 출력하세요.
print("=====실습 2======")

with open("data/08_out.txt", "w", encoding="utf-8") as f:
    f.write("프레스 점검 시작\n")
    f.write("이상 없음\n")

with open("data/08_out.txt", "r", encoding="utf-8") as f:
    print(f.read())


# ? 실습 3. a 모드로 기록 이어붙이기
#
# * 1. with open으로 08_log.txt를 추가 모드("a"), utf-8로 여세요.
# * 2. write로 "추가 기록"을 쓰고 줄바꿈 기호(\n)를 넣으세요.
# * 3. 읽기 모드("r")로 다시 열어 파일 전체를 출력하세요.
# * 4. 코드를 한 번 더 실행해 기존 내용이 남아 있는지 확인하세요.
# *    쓰기 모드("w")와 어떤 차이가 있는지 비교하세요.
print("=====실습 3=====")

with open("data/08_log.txt", "a", encoding="utf-8") as f:
    f.write("추가 기록\n")

with open("data/08_log.txt", "r", encoding="utf-8") as f:
    print(f.read())


# ? 실습 4. csv.reader로 CSV 읽기
#
# * 1. csv 모듈을 가져오세요.
# * 2. with open으로 data/08_press.csv를 읽기 모드("r"), utf-8로 여세요.
# * 3. csv.reader로 reader 객체를 만드세요.
# * 4. for문으로 헤더부터 마지막 데이터 행까지 한 행씩 꺼내 출력하세요.
print("=====실습 4=====")

import csv

with open("data/08_press.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)


# ? 실습 5. csv.writer로 CSV 쓰기
#
# * 1. csv 모듈을 가져오세요.
# * 2. with open으로 08_summary.csv를 쓰기 모드("w")로 여세요.
# *    encoding="utf-8", newline=""을 지정하세요.
# * 3. csv.writer로 writer 객체를 만드세요.
# * 4. writerow로 아래 헤더를 먼저 쓰고 데이터 두 행을 차례로 쓰세요.
print("=====실습 5=====")

header = ["설비ID", "상태"]
rows = [["PRESS-10", 1], ["PRESS-11", 1]]

import csv

with open("data/08_summary.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerow(rows[0])
    writer.writerow(rows[1])

with open("data/08_summary.csv", "r", encoding="utf-8") as f:
    print(f.read())


# ? 실습 6. CSV 읽어 조건 저장하기
#
# * 1. csv 모듈을 가져오고 data/08_press.csv를 utf-8로 여세요.
# * 2. csv.reader로 첫 행인 헤더를 읽어 따로 보관하세요.
# * 3. 나머지 행 중 여섯 번째 열인 상태가 문자열 "1"인 행만 리스트에 모으세요.
# * 4. csv.writer로 08_fail.csv에 헤더와 모은 행을 순서대로 쓰세요.
# *    원본의 여섯 열을 모두 유지하세요.
print("=====실습 6=====")

import csv

fails = []
with open("data/08_press.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    rows = list(reader)
    header = rows[0]

    for row in rows[1:]:
        if row[5] == "1":
            fails.append(row)

with open("data/08_fail.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)

    for fail in fails:
        writer.writerow(fail)
