# goods = {
#     '새우깡': 1200,
#     '비비빅': 400, 
#     '초코파이': 500, 
#     '맛동산': 1500 
# }

# totalprice = 0

# def shrimpCrackersprice():
#     global totalprice  # 외부에 있는 totalprice 변수를 사용하겠다고 선언
#     totalprice += goods['새우깡'] * shrimpCrackers
#     # 오타 수정: 함수명이 아니라 개수(shrimpCrackers)를 곱해야 하며, 바깥 따옴표를 큰따옴표("")로 변경
#     print(f"새우깡 구매 금액: {goods['새우깡'] * shrimpCrackers}원")

# def bibibigsprice():
#     global totalprice
#     totalprice += goods['비비빅'] * bibibigs
#     print(f"비비빅 구매 금액: {goods['비비빅'] * bibibigs}원")

# def chocopisprice():
#     global totalprice
#     totalprice += goods['초코파이'] * chocopis
#     print(f"초코파이 구매 금액: {goods['초코파이'] * chocopis}원")

# def matdongsansprice():
#     global totalprice
#     totalprice += goods['맛동산'] * matdongsans
#     print(f"맛동산 구매 금액: {goods['맛동산'] * matdongsans}원")

# # 입력 받기
# shrimpCrackers = int(input('새우깡 구매 개수: '))
# bibibigs = int(input('비비빅 구매 개수: '))
# chocopis = int(input('초코파이 구매 개수: '))
# matdongsans = int(input('맛동산 구매 개수: '))

# print(f'새우깡 구매 개수: {shrimpCrackers}')
# print(f'비비빅 구매 개수: {bibibigs}')
# print(f'초코파이 구매 개수: {chocopis}')
# print(f'맛동산 구매 개수: {matdongsans}')
# print('-' * 40)

# # 함수 호출
# shrimpCrackersprice()
# bibibigsprice()
# chocopisprice()
# matdongsansprice()

# print('-' * 40)
# print(f'총구매 금액: {totalprice}원')
# print('-' * 40)


# 가격표
PC_RATE = 1000  # 1시간당 1000원
DRINK_RATE = 2000  # 음료수 1개당 2000원

# 전역 변수 (공용 금고)
total_pay = 0

# 1. 이용 시간 요금을 정산하는 함수
def charge_time(hours):
    # 밖의 공용 금고(total_pay)를 사용하겠다고 선언해보세요!
    # 여기에 알맞은 코드 작성
    global total_pay 
    # 시간에 따른 요금을 계산해서 total_pay에 '누적해서 더해'보세요! (+= 사용)
    # 여기에 알맞은 코드 작성
    total_pay += PC_RATE * hours
    print(f"PC방 이용 요금: {PC_RATE * hours}원")

# 2. 음료수 요금을 정산하는 함수
def charge_drink(count):
    # 밖의 공용 금고(total_pay)를 사용하겠다고 선언해보세요!
    # 여기에 알맞은 코드 작성
    global total_pay 
    # 음료수 개수에 따른 요금을 계산해서 total_pay에 '누적해서 더해'보세요! (+= 사용)
    # 여기에 알맞은 코드 작성
    total_pay += DRINK_RATE * count
    print(f"음료수 이용 요금: {DRINK_RATE * count}원")

# 손님이 이용한 시간과 음료수 개수 입력받기
user_hours = int(input("이용 시간(시간)을 입력하세요: "))
user_drinks = int(input("주문한 음료수 개수를 입력하세요: "))

# 함수 호출해서 계산하기
charge_time(user_hours)
charge_drink(user_drinks)

print('-' * 40)
print(f"최종 결제 금액: {total_pay}원")
print('-' * 40)