import numpy as np

array = np.array([1, 2, 3, 4])
print([1, 2, 3, 4])
print(array)
print(type(array))


arange = np.arange(0, 20, 3)
print(arange)

linspace = np.linspace(0, 3, 20)
print(linspace)

print("일차원\n", np.zeros(3))
print("이차원\n", np.zeros((3, 3)))

example = np.array(
    [
        [1, 2, 3, 4],
        [8, 9, 8, 7],
    ]
)

print(
    example.ndim,
    example.shape,
    example.size,
    example.dtype,
)


f_example = example.astype(float)
print(f_example)
print(f_example.dtype)


# reshape
example_flat = np.arange(12)
print(example_flat.shape)

print(example_flat.reshape(2, 6))
print(example_flat.reshape(3, 4))
# print(example_flat.reshape(5, 2)) #! 두 차원의 곱이 12가 아니라서 오류가 발생
print(example_flat.reshape(4, -1))  #! -1은 자동으로 계산해줌


example_1 = example_flat.reshape(3, 4)
print(example_1.shape)
print(example_1.flatten().shape)
