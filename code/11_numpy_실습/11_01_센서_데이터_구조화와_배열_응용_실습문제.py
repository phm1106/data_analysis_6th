import numpy as np

# ? 11_01 실습 1. 최대 사이클타임 시점 찾기
#
# 1. CSV에서 시점과 사이클타임 열을 각각 1차원 배열로 불러오세요.
# 2. 사이클타임이 가장 긴 샷의 배열 인덱스를 찾으세요.
# 3. 그 인덱스로 시점 배열에서 실제 사이클 번호를 찾으세요.
# 4. 같은 인덱스로 사이클타임 배열에서 걸린 시간을 꺼내세요.
# 5. 사이클 번호와 사이클타임을 한 줄에 출력하고 다른 샷과 비교하세요.
#
# 예상 결과
# 50 6170.0

file_path = "data/11_diecasting_series.csv"

# 이 아래에 풀이를 작성하세요.
print("=====실습 1=====")

data = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    encoding="UTF-8",
)

time = data[:, 0]
cycle = data[:, 1]

max_index = np.argmax(cycle)
max_cycle = cycle[max_index]
print(time[max_index], max_cycle)


# ? 11_01 실습 2. 사이클타임 급변 구간 찾기
#
# 1. CSV에서 시점과 사이클타임 열을 불러오세요.
# 2. 연속한 두 샷마다 뒤 샷의 사이클타임에서 앞 샷의 사이클타임을 빼세요.
# 3. 시간이 늘어난 구간과 줄어든 구간을 함께 비교하도록 차이의 절댓값을 구하세요.
# 4. 절댓값이 가장 큰 구간의 인덱스를 찾으세요.
# 5. 구간의 시작과 끝에 해당하는 사이클 번호, 변화량의 절댓값을 차례로 출력하세요.
#    변화량은 초 단위로 소수 첫째 자리까지 표시하세요.
#
# 예상 결과
# 49 50 6133.9

file_path = "data/11_diecasting_series.csv"

# 이 아래에 풀이를 작성하세요
print("=====실습 2=====")

diff_cycle = np.diff(cycle)

abs_diff_cycle = np.abs(diff_cycle)

max_index = np.argmax(abs_diff_cycle)

start_time = time[max_index]
end_time = time[max_index] + 1
max_abs_diff_cylce = round(abs_diff_cycle[max_index], 1)

print(start_time, end_time, max_abs_diff_cylce)


# ? 11_01 실습 3. 측정 오류값 범위 안으로 보정하기
#
# 1. CSV에서 실린더압력 열을 불러오세요.
# 2. 배열의 첫 번째 값만 9999로 바꿔 측정 오류를 재현하세요. 원본 CSV는 유지하세요.
# 3. 오류가 섞인 배열의 평균을 출력하세요.
# 4. 100 미만인 값은 100으로, 300 초과인 값은 300으로 바꾸세요. 나머지는 유지하세요.
# 5. 보정한 배열의 평균을 출력하고 보정 전과 비교하세요. 두 평균은 소수 첫째 자리까지 표시하세요.
#
# 예상 결과
# 421.5
# 227.5

file_path = "data/11_diecasting_series.csv"

# 이 아래에 풀이를 작성하세요.
print("=====실습 3=====")

press = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=2,
    encoding="UTF-8",
)

press[0] = 9999
print(round(press.mean(), 1))
fixed = np.clip(press, 100, 300)
print(round(fixed.mean(), 1))


# ? 11_01 실습 4. 상태를 세 단계로 나누어 세기
#
# 1. CSV에서 사이클타임 열을 불러오세요.
# 2. 샷마다 다음 기준에 따라 상태 번호를 부여하세요.
#    0 정상    50초 미만
#    1 경고    50초 이상 1000초 미만
#    2 잼      1000초 이상
# 3. 정상, 경고, 잼 순서로 각 상태의 건수를 세세요.
# 4. 상태별 건수를 전체 샷 수로 나누어 비율을 구하세요.
# 5. 건수 배열과 비율 배열을 한 줄씩 출력하세요. 경고와 잼을 합친 비율도 확인하세요.
#
# 예상 결과
# [46  2  2]
# [0.92 0.04 0.04]

file_path = "data/11_diecasting_series.csv"

# 이 아래에 풀이를 작성하세요.
print("=====실습 4=====")

cycle = data[:, 1]

label = np.where(cycle < 50, 0, np.where(cycle >= 1000, 2, 1))
kinds, counts = np.unique(label, return_counts=True)
print(counts)
print(counts / len(data))


# ? 11_01 실습 5. 다중 센서 행렬 만들고 구간 잘라내기
#
# 1. CSV에서 사이클타임, 실린더압력, 주조압력, 형체력 열을 각각 불러오세요.
# 2. 위 순서대로 배열을 위아래로 쌓으세요. 한 행은 센서 하나, 한 열은 한 시점을 나타냅니다.
# 3. 전체 배열의 형태를 출력하세요.
# 4. 네 센서 모두에 대해 마지막 10개 사이클에 해당하는 구간만 추출하세요.
# 5. 추출한 배열의 형태를 출력하고 행 수는 그대로인지, 열 수만 줄었는지 확인하세요.
#
# 예상 결과
# (4, 50)
# (4, 10)

file_path = "data/11_diecasting_series.csv"

# 이 아래에 풀이를 작성하세요.
print("=====실습 5=====")

cycle = data[:, 1]
cylider_press = data[:, 2]
casting_press = data[:, 3]
clamp_force = data[:, 4]

stack_sensor = np.stack([cycle, cylider_press, casting_press, clamp_force])

final_ten = stack_sensor[:, -10:]

print(stack_sensor.shape)
print(final_ten.shape)


# ? 11_01 실습 6. 이상 시점 한 번에 정리하기
#
# 1. 원본 CSV에서 시점, 사이클타임, 실린더압력 열을 다시 불러오세요.
# 2. 사이클타임이 가장 긴 샷의 번호와 사이클타임을 출력하세요.
# 3. 연속한 두 샷의 사이클타임 차이가 절댓값 기준으로 가장 큰 구간을 찾으세요.
#    구간의 시작 번호와 끝 번호를 출력하세요.
# 4. 사이클타임이 50초 이상이거나 실린더압력이 150 미만이면 경고로 분류하세요.
#    두 조건을 모두 만족한 샷은 한 번만 세고, 전체 샷 중 경고 비율을 출력하세요.
# 5. 사이클타임이 가장 긴 샷 3개의 번호를 사이클타임이 긴 순서대로 출력하세요.
#
# 예상 결과
# 50 6170.0
# 49 50
# 0.12
# [50 48 43]

file_path = "data/11_diecasting_series.csv"

# 이 아래에 풀이를 작성하세요.
print("=====실습 6=====")

time = data[:, 0]
cycle = data[:, 1]
cylider_press = data[:, 2]

# (1)
max_index = np.argmax(cycle)
print(time[max_index], cycle[max_index])

# (2)
diff_cycle = np.diff(cycle)
abs_diff_cycle = np.abs(diff_cycle)
max_index = np.argmax(abs_diff_cycle)

start_time = time[max_index]
end_time = time[max_index] + 1

print(start_time, end_time)

# (3)
label = (cycle >= 50) | (cylider_press < 150)
print(np.mean(label))

# (4)
top_3_cycle_index = np.argsort(cycle)[-3:][::-1]
print(time[top_3_cycle_index])
