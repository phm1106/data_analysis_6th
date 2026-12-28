# numpy 인덱싱
# 1차원 인덱싱
import numpy as np

temp = np.array([70, 72, 71, 95, 73])
print(temp[0])
print(temp[-1])

# 1차원 슬라이싱
print(temp[1:4])
print(temp[0:5:2])

# 2차원 인덱싱
data = np.linspace(1, 20, 20).reshape(4, 5)
print(data)
print(data[0, 1])
print(data[0:2, 2])
print(data[1, 2:])


# 배열 연산 (스칼라)
temp_1 = np.array([30, 42, 31])
temp_2 = np.array([41, 22, 54])
print(temp_1 + temp_2)
print(temp_1 - 30)

# 브로드캐스팅
table = np.array([[75, 2.3], [95, 6.8]])
base = np.array([70, 2.0])
print(table - base)

# 비교 연산과 불리언 배열
vals = np.array([70, 95, 71, 88, 73])
print(vals > 85)

# 불리언 인덱싱
print(vals[vals > 85])

# np.where 조건 처리
print(np.where(vals > 85, 1, 0))

# 다중 조건 결합
print(vals[(vals > 70) & (vals < 90)])
print(vals[(vals < 71) | (vals > 90)])

# 합계와 평균
s = np.array([70, 72, 71, 95, 73])
print(s.sum())
print(s.mean())

# 중앙값
print(np.median(s))

# 촤대 최소
print(s.max(), s.min())

# 분산, 표쥰편차
print(round(s.var(), 2))
print(round(s.std(), 2))

# 넘파이 파일 가져오기
rpm = np.loadtxt(
    "data/10_mct_tool.csv",
    delimiter=",",
    skiprows=1,
    usecols=4,
    encoding="UTF-8",
)

print(rpm)
