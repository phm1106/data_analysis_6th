# replace() 메서드
# * replace("A", "B") 문자열의 모든 A를 B로 교체
raw_status = "  정   상   가 동 "
print(raw_status.replace(" ", ""))

phone_num = "010-1234-5678"
print(phone_num.replace("-", ""))

fruit_basket = "사과, 배, 복숭아, 포도"
print(fruit_basket.replace(",", " /"))

text = " #  정 상#가  동 #"
trimmed_text = text.replace(" ", "").replace("#", "")
print(trimmed_text)

# split() 메서드
# * split("/") /를 구분자로 사용하여 문자열을 나누고 리스트에 저장한다.
# * 인자로 구분자를 주지 않으면 공백으로 나눈다.
fruit_basket = "사과, 배, 복숭아, 포도"
print(fruit_basket.split(", "))

cafe_menu = "에스프레소 아메리카노 카페라떼"
print(cafe_menu.split())

# join() 메서드
split_basket = fruit_basket.split(", ")
joined_basket = ", ".join(split_basket)
print("쪼개짐:", split_basket)
print("다시 붙임:", joined_basket)
joined_basket_2 = "".join(split_basket)
print("빈 값으로 붙임:", joined_basket_2)
joined_basket_3 = "/".join(split_basket)
print("/로 붙임:", joined_basket_3)

# split()과 join() 함께 사용, replace()와 비교
fruits = "사과,배,감"
split = fruits.split(",")
joined = "/".join(split)
print("split+join 사용:", joined)
# * "사과, 배, 감" => "사과/배/감" => 결과는 replace(",", "/")와 동일!
print("replace 사용:", fruits.replace(",", "/"))
