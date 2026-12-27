# ? 09_03 실습 1. 검사 파일의 행 수 확인하기
#
# * ICT 검사 파일을 모두 읽었는지 열 수와 데이터 행 수로 확인하세요.
#
# * 1. 이 실습부터 실습 6까지 한 파일에 이어서 작성하세요.
# * 2. data/09_ict_inspection_dirty.csv를 사용하세요.
# * 3. 파일 경로를 받아 첫 줄의 열 이름과 나머지 행을 따로 반환하는 함수를 만드세요.
# * 4. 파일이 없으면 "파일 없음"과 경로를 출력하고 빈 리스트 두 개를 반환하세요.
# * 5. 열 개수와 헤더를 제외한 데이터 행 수를 출력하세요. 전체 행은 그대로 보관하세요.
#
# 예상 결과
# 열 7개, 데이터 21행
print("=====실습 1=====")

import csv, os


def read_csv(file_path):
    try:
        with open(file_path, "r", encoding="UTF-8") as f:
            rows = list(csv.reader(f))
            return rows[0], rows[1:]
    except FileNotFoundError:
        print("파일 없음", file_path)
        return [], []


header, rows = read_csv("data/09_ict_inspection_dirty.csv")
print(f"열 {len(header)}개, 데이터 {len(rows)}행")


# ? 09_03 실습 2. 부품별로 검사 기록 분류하기
#
# * 부품이 몇 종류인지, 부품명이 빠진 기록은 몇 건인지 확인하세요.
#
# * 1. 실습 1에서 읽은 전체 21행을 받아 부품명별로 분류하는 함수를 만드세요.
# * 2. 두 번째 칸의 부품명이 같으면 해당 행 전체를 같은 목록에 모으세요.
# * 3. 부품명이 비어 있으면 분류에서만 제외하고 건수를 세세요.
# * 4. 부품명을 키로, 각 부품의 행 목록을 값으로 갖는 딕셔너리와 제외 건수를 반환하세요.
# * 5. 부품 종류 수와 제외 건수를 출력하세요. 아직 측정값은 검사하지 않습니다.
#
# 예상 결과
# 부품 5종, 부품명 누락 2건
print("=====실습 2=====")


def group_by_part(data):
    part = {}
    miss = 0
    for row in data:
        row_name = row[1]
        if row_name == "":
            miss += 1
            continue

        # if row_name not in part:
        #     part[row_name] = []
        # part[row_name].append(row)
        part.setdefault(row_name, []).append(row)
    return part, miss


parts, miss = group_by_part(rows)
print(f"부품 {len(parts)}종, 부품명 누락 {miss}건")


# ? 09_03 실습 3. 숫자로 읽히는 측정값의 통계 구하기
#
# * 범위 검사를 하기 전의 측정값 통계를 구해 이후 결과와 비교하세요.
#
# * 1. 행 목록과 열 인덱스를 받아 해당 열의 통계를 반환하는 함수를 만드세요.
# * 2. 해당 칸이 없거나 실수로 변환할 수 없는 행만 제외하세요. 음수는 포함하세요.
# * 3. 개수, 평균, 최대, 최소를 딕셔너리로 반환하세요. 평균은 소수 둘째 자리까지 씁니다.
# * 4. 숫자가 하나도 없으면 None을 반환하세요.
# * 5. 실습 1의 전체 21행에서 측정값(인덱스 2)의 통계를 구해 출력하세요.
#
# 예상 결과
# 개수 17건, 평균 1623.22
# 최대 4366.23, 최소 -999.0
print("=====실습 3=====")


def calc_stats(data, idx):
    values = []
    for row in data:
        try:
            values.append(float(row[idx]))
        except (IndexError, ValueError):
            continue

    if not values:
        return None

    len_valnes = len(values)

    return {
        "count": len_valnes,
        "average": round(sum(values) / len_valnes, 2),
        "max": max(values),
        "min": min(values),
    }


data_stats = calc_stats(rows, 2)
print(f"""개수 {data_stats['count']}건, 평균 {data_stats["average"]}
최대 {data_stats["max"]}, 최소 {data_stats["min"]}""")


# ? 09_03 실습 4. 유효한 측정값과 제외 사유 구분하기
#
# * 검사팀이 원본을 다시 볼 수 있도록 제외한 행의 번호와 사유를 남기세요.
#
# * 1. 실습 1에서 읽은 전체 21행을 검사하세요. 헤더가 1행이므로 첫 데이터는 2행입니다.
# * 2. 측정값 칸이 없거나 비었거나 실수로 변환되지 않으면 그 행을 제외하세요.
# * 3. 0 이상 5000 이하만 유효합니다. 범위를 벗어나면 직접 예외를 발생시키세요.
# * 4. 유효한 행 전체를 담은 목록과 (원본 행 번호, 제외 사유) 목록을 함께 반환하세요.
# * 5. 사유는 "열 없음", "빈칸", "숫자 변환 실패", "범위 밖"으로 구분하세요.
# *    유효 건수와 제외 건수를 출력한 뒤 제외 내역을 원본 순서대로 출력하세요.
#
# 예상 결과
# 유효 16건, 제외 5건
# [(17, '빈칸'), (18, '빈칸'), (19, '숫자 변환 실패'), (20, '빈칸'), (22, '범위 밖')]
print("=====실습 4=====")


def verify_value(value, low=0, high=5000):
    if not value.strip():
        raise ValueError("빈칸")

    try:
        float_v = float(value)
    except ValueError:
        raise ValueError("숫자 변환 실패")

    if not (low <= float_v <= high):
        raise ValueError("범위 밖")
    return float_v


def verify_rows(data, idx, low=0, high=5000):
    valid_rows = []
    invalid_rows = []
    for i, row in enumerate(data):
        try:
            verify_value(row[idx], low=0, high=5000)
            valid_rows.append(row)
        except IndexError:
            invalid_rows.append((i, "열 없음"))
        except ValueError as e:
            invalid_rows.append((i, e))

    return valid_rows, invalid_rows


valid_rows, invalid_row_info = verify_rows(rows, 2)


# ? 09_03 실습 5. 유효한 측정값으로 리포트 작성하기
#
# * 검사 담당자에게 전달할 최종 통계와 제외 건수를 한 파일에 정리하세요.
#
# * 1. 실습 4의 유효 행으로 측정값의 평균, 최댓값, 최솟값을 다시 계산하세요.
# * 2. 전체, 유효, 제외 건수를 먼저 적으세요. 평균은 소수 둘째 자리까지 표시하세요.
# * 3. 아래 견본에 맞춰 작업 폴더에 09_report.txt로 저장하세요.
# *    유효 행이 없으면 저장하지 마세요.
# * 4. 저장한 파일을 열어 실습 3과 비교하세요. 평균과 최솟값이 어떻게 달라졌나요?
#
# 09_report.txt 파일 내용
# === ICT 검사 분석 리포트 ===
# 전체 21행, 유효 16건, 제외 5건
# 측정값 통계
# 평균 1787.11
# 최대 4366.23
# 최소 0.0


def save_report(path, row_data, stats, valid, invalid):

    contents = f"""=== ICT 검사 분석 리포트 ===
전체 {len(row_data)}행, 유효 {len(valid)}건, 제외 {len(invalid)}건
측정값 통계
평균 {stats["average"]}
최대 {stats["max"]}
최소 {stats["min"]}
"""
    with open(path, "w", encoding="UTF-8") as f:
        f.write(contents)


save_report(
    path="data/09_report.txt",
    row_data=rows,
    stats=data_stats,
    valid=valid_rows,
    invalid=invalid_row_info,
)

# ? 09_03 실습 6. 부품별 유효 건수 검산하기
#
# * 최종 리포트의 유효 건수와 부품별 검사 건수 합계가 일치하는지 확인하세요.
#
# * 1. 실습 4에서 통과한 행만 부품별로 다시 분류하세요.
# * 2. 부품명을 오름차순으로 정렬해 부품별 건수를 딕셔너리로 출력하세요.
# * 3. 합계와 전체 유효 행 수의 일치 여부를 예시처럼 출력하세요.
# * 4. [선택] 분류 전후의 검사ID 목록을 각각 정렬해 서로 같은지 확인하세요.
#
# 예상 결과
# {'A2': 4, 'B2': 3, 'D2': 3, 'E2': 3, 'F2': 3} 합계 16건 True
#
# 선택 과제의 예상 결과
# 검사ID 일치 True

valid_parts, miss = group_by_part(valid_rows)
part_counts = {}
counts = 0
for part in sorted(valid_parts):
    n = len(valid_parts[part])
    part_counts[part] = n
    counts += n

before, after = [], []

for row in valid_rows:
    before.append(row[0])

for part in valid_parts.values():
    for row in part:
        after.append(row[0])

sorted(before) == sorted(after)

print(part_counts, f"합계 {counts}건 {sorted(before) == sorted(after)}")
