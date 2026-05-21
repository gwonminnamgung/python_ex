# - 오늘 날짜를 구한다.
# - 차량 번호 4자리를 입력한다.
# - 2부제에 따라 오늘 날짜와 차량번호를 비교해서 입차 가능 여부를 출력한다.

from datetime import datetime
dayNum = print(datetime.today())
carNumber = int(input('차량번호를 4자리를 입력하세요: '))
print(f'오늘 날짜 : {dayNum}일')
if dayNum % 2 == 0:
    print('오늘 입차: 번호가 짝수인 차량')
else:
    print('오늘 입차: 번호가 홀수인 차량')

if dayNum % 2 == carNumber % 2:
    print('귀하의 차량은 입차 가능합니다.')
else:
    print('귀하의 차량은 입차 불가합니다.')    