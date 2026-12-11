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
