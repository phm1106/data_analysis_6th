# ? 실습 1. 기본값 인자 함수 만들기

# * 1. 온도 temp와 기준값 limit를 받는 함수 status를 정의하세요.
# *    필수 매개변수 temp를 앞에 두고, limit의 기본값은 90으로 지정하세요.
# * 2. 온도가 기준값을 초과하면 "경고", 그 외에는 "정상"을 출력하세요.
# * 3. 온도 78과 95에 대해 각각 limit를 생략하고 함수를 호출하세요.
# * 4. 온도 50에 대해 limit를 40으로 지정하고 함수를 호출하세요.
print("=====실습 1=====")


def status(temp, limit=90):
    if temp >= limit:
        return print("경고")
    return print("정상")


status(78)
status(95)
status(50, 40)


# ? 실습 2. 지역변수 관찰하기

# * 1. calc 함수 안에서 10과 20을 더한 값을 변수 result에 저장하세요.
# * 2. 함수 안에서 result를 출력하도록 작성하고 calc를 호출하세요.
# * 3. 함수 밖에서도 result를 출력해 어떤 오류가 발생하는지 확인하세요.
# * 4. 함수 안과 밖에서 결과가 다른 이유를 지역변수의 범위와 연결해 설명하세요.
print("=====실습 2=====")

result = 10


def calc(a, b):
    result = a + b
    print(result)


calc(10, 20)
print(result)
#! 지역변수는 호출되는 함수가 실행되는 동안만 살아있기 때문에
#! 함수 밖에서 따로 호출하면 에러 발생


# ? 실습 3. 처리 흐름 만들기

# * 1. 두 수를 받아 평균을 반환하는 함수 average를 정의하세요.
# * 2. 값을 받아 90을 초과하면 "경고", 그 외에는 "정상"을 출력하는
# *    함수 judge를 정의하세요.
# * 3. 80과 90을 average에 전달하고 반환값을 변수 avg에 저장하세요.
# * 4. avg를 judge에 전달해 판정 결과를 확인하세요.
print("=====실습 3=====")


def average(a, b):
    return (a + b) / 2


def judge(c):
    if c > 90:
        return print("경고")
    else:
        return print("정상")


avg = average(80, 90)
print(avg)
judge(avg)


# ? 실습 4. 센서 분석 함수 세트 만들기

# * 1. 센서값 리스트를 받아 평균을 반환하는 함수 average를 정의하세요.
# * 2. 평균과 기준값 limit를 받는 함수 status를 정의하세요.
# *    limit의 기본값은 90입니다. 평균이 기준값을 초과하면 "경고",
# *    그 외에는 "정상"을 반환하세요.
# * 3. 아래 센서값의 평균을 구하고 그 결과를 status에 전달하세요.
# * 4. 평균과 상태를 한 줄에 출력하세요.
print("=====실습 4=====")

values = [78, 92, 85]


def get_avg(num_list):
    if not num_list:
        print("비어있는 리스트입니다.")
    else:
        return sum(num_list) / len(num_list)


def status(average, limit=90):
    if limit > 90:
        return "경고"
    else:
        return "정상"


avg = get_avg(values)
print(f"{avg} {status(avg)}")
