import numpy as np

# 비어있는 값을 nan으로 처리한 후 배열로 만들어서 반환
ct = np.genfromtxt(
    "data/11_diecasting_series.csv",
    delimiter=",",
    skip_header=1,
    usecols=1,
    encoding="UTF-8",
)

# fancy indexing
vib = np.array([2.1, 2.3, 2.0, 5.8])
pick = np.array([0, 3])
print(vib[pick])

# sort, argsort
print(np.sort(vib))
print(np.argsort(vib))

# diff
change = np.diff(vib)
print(change)
print(vib.size, change.size)

# clip
press = np.array([4.5, 9999.0, 4.6, -1.0])
fixed = np.clip(press, 0, 10)
print(fixed)

print(np.round(2.666666, 2))
print(np.abs(press))

# cumsum
print(np.cumsum(vib))

# where 메서드 중첩
vib = np.array([2.1, 3.5, 2.0, 6.2])
label = np.where(vib >= 5, 2, np.where(vib >= 3, 1, 0))
print(label)

# unique
status = np.array([0, 0, 1, 0, 2, 1, 0, 6, 3, 7, 9])
kinds, counts = np.unique(status, return_counts=True)
print(kinds, counts)

# bincount
print(np.bincount(status))

# concatenate, stack
am = np.array([2.0, 2.1, 2.2])
pm = np.array([2.3, 2.4, 2.5])
print(np.concatenate([am, pm]))
print(np.stack([am, pm]))
