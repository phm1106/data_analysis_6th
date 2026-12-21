# ? 실습 1번
print("=====실습 1=====")


def check(name):
    print(f"{name} 점검 시작")


check("압축기A")
check("펌프1")


# ? 실습 2번
print("=====실습 2=====")


def check(name, temp):
    print(f"{name} {temp}도")


check("모터", 78)
check("펌프", 92)


# ? 실습 3번
print("=====실습 3=====")


def check(name, temp):
    print(f"{name} {temp}도")


check(name="모터", temp=78)
check(name="펌프", temp=92)


# ? 실습 4번
print("=====실습 4=====")


def calc_avg(num_list):
    list_len = len(num_list)
    if list_len != 0:
        return sum(num_list) / list_len
    else:
        print("비어있는 리스트입니다.")


list_avg = calc_avg([10, 30, 50, 70])
print(list_avg)


# ? 실습 5번
print("=====실습 5=====")


def sensor_status(sensors_list):
    if not sensors_list:
        print("리스트가 비어있습니다.")
        return

    min_value = sensors_list[0]
    max_value = sensors_list[0]
    for i in sensors_list:
        if i < min_value:
            min_value = i

        if i > max_value:
            max_value = i

    return min_value, max_value, calc_avg(sensors_list)


min_v, max_v, avg_v = sensor_status([78, 85, 92])
print(min_v, max_v, avg_v)
