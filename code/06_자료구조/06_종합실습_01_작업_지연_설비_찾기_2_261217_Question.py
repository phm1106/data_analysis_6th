# ? 02_01~06_02 종합 실습  |  문제 1. 작업 지연 설비 찾기  ★★★☆☆

# * 다음 교대조에 점검을 요청할 설비는 무엇일까요?
# * 작업 시간이 20.8초를 넘으면 지연으로 봅니다. 정확히 20.8초면 지연이 아닙니다.
# * 같은 설비에서 지연이 2회 이상 발생하면 점검을 요청합니다. 연속일 필요는 없습니다.

# * 첫째 줄에는 설비 ID를 키로, 지연 횟수를 값으로 하는 딕셔너리를 출력하세요.
# * 지연이 0회인 설비도 포함하세요. 딕셔너리의 키 순서는 자유입니다.
# * 둘째 줄에는 이 딕셔너리에서 고른 점검 대상 ID를 오름차순 리스트로 출력하세요.

"""
[주어진 데이터의 예상 출력]
지연 횟수 {'DIE-A-01': 4, 'DIE-B-01': 2, 'DIE-B-02': 2, 'DIE-A-02': 1, 'DIE-C-01': 0}
점검 대상 ['DIE-A-01', 'DIE-B-01', 'DIE-B-02']
"""

# 문자열 하나가 작업 한 건입니다. 내용이 같아도 서로 다른 작업입니다.
records = [
    "DIE-A-01,20.7",
    "DIE-B-01,20.7",
    "DIE-B-01,20.8",
    "DIE-B-02,20.6",
    "DIE-A-01,20.6",
    "DIE-A-01,20.6",
    "DIE-A-01,20.9",
    "DIE-A-01,20.9",
    "DIE-B-02,20.9",
    "DIE-A-01,20.8",
    "DIE-B-01,21.0",
    "DIE-A-01,20.8",
    "DIE-A-02,20.8",
    "DIE-A-02,20.9",
    "DIE-B-02,20.8",
    "DIE-B-01,20.9",
    "DIE-A-01,20.9",
    "DIE-A-02,20.7",
    "DIE-A-01,20.9",
    "DIE-B-02,20.8",
    "DIE-B-02,20.9",
    "DIE-B-02,20.7",
    "DIE-B-02,20.8",
    "DIE-B-02,20.7",
    "DIE-C-01,20.7",
]
time_limit = 20.8
min_delays = 2

# ── 06_02 풀이 ────────────────────────────────────────────
# 주어진 변수를 사용하세요. 설비 ID나 기록 순서가 달라져도 동작해야 합니다.

# records를 list에서 dictionary로 바꾸기.
records_key = []
records_value = []
dict_records = {}

for i in records:
    texts = i.split(",")
    records_key.append(texts[0])
    records_value.append(float(texts[1]))

for j in range(len(records_key)):
    key = records_key[j]
    value = records_value[j]
    if key in dict_records:
        dict_records[key] = dict_records[key] + [value]
    else:
        dict_records[key] = [value]
# dict_records에 key가 들어가 있으면 dict_records의 value는 기존의 value에 또 다른 value 값을 추가한다.
# j=0 -> key=DIE-A-01, dict_records={} -> else -> dict_records[DIE-A-01] = [20.7] -> dict_records{'DIE-A-01':[20.7]}
# j=4에서 key=DIE-A-01이 나오면 dict_records에는 이미 DIE-A-01가 있기 때문에 [20.7]에 20.6이 추가된다. dict_records{'DIE-A-01':[20.7, 20.6]}

# print(dict_records)

# 지연 횟수
count_list = []
for v in dict_records.values():
    count = 0
    for num in v:
        if num > time_limit:
            count += 1
    count_list.append(count)

count_delay = dict(zip(list(dict_records.keys()), count_list))
print(f"지연 횟수 {count_delay}")

# 점검 대상
inspection = []
for key, value in count_delay.items():
    if value >= 2:
        inspection.append(key)
print(f"점검대상 {sorted(inspection)}")
