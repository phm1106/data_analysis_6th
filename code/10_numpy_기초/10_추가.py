import numpy as np


def read_data(path):
    return np.loadtxt(
        path,
        delimiter=",",
        skiprows=1,
        encoding="UTF-8",
        dtype=str,
    )


def get_col_status(data, col_index):
    selected_col = data[:, col_index].astype(int)
    avg = selected_col.mean()
    median = np.median(selected_col)
    std = selected_col.std()
    return round(avg, 2), round(median, 2), round(std, 2)


def check_low_rpm(data):
    rpm = data[:, 3].astype(int)
    low_rpm = rpm < 2000
    return data[:, 0][low_rpm], rpm[low_rpm]


def get_rpm_variation(data):
    rpm = data[:, 3].astype(float)
    rpm_goal = data[:, 5].astype(float)
    return rpm_goal - rpm


def print_data_summary(data, name):
    avg, median, std = get_col_status(data, 3)
    low_time, low_rpm = check_low_rpm(data)
    print(f"""{name}
평균: {avg}, 중앙값: {median}, 표준편차: {std}
저속 경과초: {low_time}
저속 회전수: {low_rpm}
회전수 2000미만 데이터 개수: {len(low_rpm)}
""")


mct_a = read_data("data/10_mct_A.csv")
mct_b = read_data("data/10_mct_B.csv")


# 평균, 중앙값, 표준편차

print_data_summary(data=mct_a, name="mct_a")
print_data_summary(data=mct_b, name="mct_b")

a_variation = get_rpm_variation(mct_a)
b_variation = get_rpm_variation(mct_b)


print(
    round(a_variation.mean(), 2),
    round(np.median(a_variation), 2),
    round(a_variation.std(), 2),
)
print(
    round(b_variation.mean(), 2),
    round(np.median(b_variation), 2),
    round(b_variation.std(), 2),
)
