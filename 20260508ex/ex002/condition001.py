# # 조건문(if문)
# '''
# if 조건식:
#     실행문
# '''
# num = 5
# if num > 10:
#     print('num은 10보다 크다.----')

'''
if키워드: 조건문을 선언하기 위한 키워드로 '만약 ~ 라면'의 뜻을 가지고 있다.
조건식: 특정 조건을 기술한다. 조건식의 결과에 따라 실행문의 실행 여부가 결정된다.
콜론: 코드 블록의 시작을 나타내는 것으로 콜론 이후부터가 실행될 문장이다.
실행문: 조건식의 결과가 참(True)인 경우 실행하는 명령문입니다. 
        조건식이 거짓(False)이면 실행되지 않는다.
'''

# # 사용자가 입력한 정수가 10보다 크면 실행문을 출력하는 프로그램을 만들어 봅시다.
# num = int(input('please input integer number'))

# if num > 10:
#     print(f'{num}은 10보다 크다.')

# if num == 10:
#     print(f'{num}은 10과 같다.')

# if num < 10:
#     print(f'{num}은 10보다 작다')

# #quiz) 속도위반 경고하기
# # 제한 속도가 50km/h인 도로에서 속도위반을 하는 자동차에 경고를 하는 프로그램을 만들어 봅시다.

# speedLimit = int(input('자동차의 현재 속도를 입력하세요: '))

# if speedLimit > 50:
#     print(f'{speedLimit}km입니다 제한 속도를 위반하셨습니다!!.')
    
# if speedLimit <= 50:
#     print(f'{speedLimit}km입니다 안전 운행하세요.')

# speedLimit = 40
# if speedLimit <= 50: print(f'정상 운행~.') # 한줄만 있으면 가능
   
# num = 5
# if num > 0:
#     print('num은 0보다 크다.')

#               print('num은 0보다 크다.') # error
    

# num = 5
# if num > 0:
#        pass # 일단 넘기다.(나중에 코딩하겠다는 뜻)


# if ~ else 구문 -> 양자택일(조건이 틀리면 else 실행)
# else: 그렇지 않으면~
#  myScore = 70
# if myScore >= 90:
#     print('용돈 획득~')

# if myScore < 90:
#     print('빠따~')

# if myScore >= 90:
#    print('용돈 획득~~')
# else:
#   print('빠따~')

# if ~ elif 구문 -> 다중선택
'''
점수가 90점 이상이면 'A' 출력
점수가 80점 이상 ~ 90점 미만이면 'B' 출력
점수가 70점 이상 ~ 80점 미만이면 'C' 출력
점수가 60점 이상 ~ 70점 미만이면 'D' 출력
'''


# myScore = int(input('점수 입력:'))
# if myScore >= 90:
#  print('A')
# elif myScore >= 80:
#  print('B')
# elif myScore >= 70:
#  print('C')
# elif myScore >= 60:
#  print('D')
# else:        # 나머지 
#  print('F')
'''
myScore = int(input('점수 입력:')) # 85
if myScore >= 90:
 print('A')
elif myScore >= 70:   # -> 순차적으로 처리하게 때문에 C로 값이 나온다 Warning!!
 print('C')
elif myScore >= 80:
 print('B')
elif myScore >= 60:
 print('D')
else:
 print('F')
'''
# myScore = int(input('점수 입력:')) # 85
# if myScore >= 90:
#  print('A')
# elif (myScore >= 70) and (myScore < 80): # 70이상 80미만
#  print('C')
# elif (myScore >= 80) and (myScore < 90):
#  print('B')
# elif (myScore >= 60) and (myScore < 70):
#  print('D')
# else:
#  print('F')

# quiz) 자동 주문 시스템 만들기
'''
다국어를 지원하는 식당에서 사용할 자동 주문 시스템을 만들고자 합니다.
1번을 누르면 한국어로, 2번을 누르면 영어로, 3번을 누르면 중국어로, 
그외 번호는 영어로 주문을 받는 프로그램을 만들어 봅시다

1.대한민국       2.USA      3.中国
1:주문하시겠습니까?
2:Would you like to order?
3.您要点餐吗？
그외.Would you like to order?
'''

# KOREA_NUMBER = 1 # -> 상수 한번 데이터가 초기화 되면 영원히 못바꿈 
# USA_NUMBER = 2
# CHINA_NUMBER = 3
# selectedNumber = int(input('1.대한민국       2.USA      3.中国\n: '))

# if selectedNumber == KOREA_NUMBER:
#     print('주문하시겠습니까?')
# elif selectedNumber == USA_NUMBER = 2:
#     print('Would you like to order?')
# elif selectedNumber == CHINA_NUMBER:
#     print('您要点餐吗？')
# else :
#     print('Would you like to order?')

    
# quiz) 국가재난지원금 수령액 조회하기
'''
다음은 가구 인원수에 따른 국가재난지원금 수령액을 안내하는 프로그램입니다.
표를 참고하여 프로그램을 만들어봅시다.
1인가구 : 400,000원
2인가구 : 600,000원
3인가구 : 800,000원
4인이상가구: 1,000,000원
'''
# single_person = 1
# two_person = 2
# three_person = 3

# print('1.1인가구  2.2인가구  3.3인가구  4.4인이상가구')
# received_amount = int(input('숫자를 입력하세요: '))
# if received_amount == single_person:
#     print('400,000원')
# elif received_amount == two_person:
#     print('600,000원')
# elif received_amount == three_person:
#     print('800,000원')
# else :
#        print('1,000,000원')


'''
다음 요구사항을 충족하는 프로그램을 if~elif문을 이용해서 만드시오.
- BMI지수를 입력한다.
- BMI지수가 90 이하면 '저체중'을 출력한다.
- BMI지수가 90 초과~110 이하면 '정상 체중'을 출력한다.
- BMI지수가 110 초과~120 이하면 '과체중'을 출력한다.
- BMI지수가 120 초과~140 이하면 '비만'을 출력한다.
- BMI지수가 140 초과면 '고도 비만'을 출력한다.
'''
 # 나중에 만들어보기

 # 중첩 조건문
 # 조건문 내에 또 다른 조건문을 쓸 수 있는데 이를 중첩 조건문이라고 합니다.
 # 사용자가 입력한 정수에서 양수(0도 포함)인지를 판단하고 양수라면 홀/짝인지 구분하자.

# myInteger = int(input('정수 입력: '))
# if myInteger > 0:
#     if myInteger % 2 == 0:
#         print('짝수')
#     else:
#         print('홀수')
# else:
#     print('음수')

# # 짝수/홀수를 판별하는 프로그램을 만들자!
# num = int(input('사용자야~~ 양의 정수 입력해주라~'))
# if num > 0:
#     if num % 2 == 0:
#         print('짝수')
#     else:
#         print('홀수')
# else:
#     print('입력한 정수는 0또는 음수 입니다.')


# quiz)
'''
출생연도 끝자리(endBirthYear)와 나이 (age)를 입력하면 다음 요구사항에 맞춰 
마스크 구매 가능한 요일을 출력하는 프로그램을 만드시오.

- 공적 마스크 판매 관련해서 출생연도 끝자리를 이용한 5부제를 다음과 같이 실시한다.
- 1,6 -> 월
- 2,7 -> 화
- 3,8 -> 수
- 4,9 -> 목
- 5,0 -> 금
- 만 65이상 어르신은 언제든지 구매 가능하다.

'''

# endrBirthYear = int(input('출생연도 끝자리 입력: '))
# age = int(input('나이 입력: '))

# if age < 65:
#     if endrBirthYear == 1 or endrBirthYear == 6:
#         print('월요일에 구매 가능합니다.')
#     elif endrBirthYear == 2 or endrBirthYear == 7:
#         print('화요일에 구매 가능합니다.')
#     elif endrBirthYear == 3 or endrBirthYear == 8:
#         print('수요일에 구매 가능합니다.')
#     elif endrBirthYear == 4 or endrBirthYear == 9:
#         print('목요일에 구매 가능합니다.')    
#     elif endrBirthYear == 5 or endrBirthYear == 0:
#         print('금요일에 구매 가능합니다.')
# else:
#     print('언제나 구매 가능합니다.')

# # 날짜 관련 모듈: datetime
# from datetime import datetime

# # 현재 일 구하기
# print(datetime.today().weekday())  # 4 (0: 월 1: 화 2: 수 3: 목 4: 금)
#                                      # 8

# - 오늘 날짜를 구한다.
# - 차량 번호 4자리를 입력한다.
# - 2부제에 따라 오늘 날짜와 차량번호를 비교해서 입차 가능 여부를 출력한다.

# - 오늘 날짜를 구한다.
# from datetime import datetime
# dayNum = datetime.today().day

# # - 차량 번호 4자리를 입력한다.
# carNum = int(input('차량 번호 4자리 입력하세요.'))

# print(f'오늘 날짜 : {daynum}일')  # 오늘 날짜 : 8일

# if dayNum % 2 == 0:
#     print('오늘 입차: 번호가 짝수인 차량')
# else:
#     print('오늘 입차: 번호가 홀수인 차량')

# if dayNum % 2 == carNum % 2:
#     print('귀하의 차량은 입차 가능합니다.')
# else:
#     print('귀하의 차량은 입차 불가합니다.')

# # 사용자로부터 시간을 입력받습니다.
# time = int(input("최초 장비를 사용하기까지 걸린 시간(초)을 입력하세요. "))

# # 조건에 따른 생존율 판별
# if time <= 60:
#     print('생존율: 85%')
# elif time <= 120:
#     print('생존율: 76%')
# elif time <= 180:
#     print('생존율: 66%')
# elif time <= 240:
#     print('생존율: 57%')

# elif time <= 300:
#     print('생존율: 47%')
# else:
#     print('생존율: 25% 미만')

# price = 0
# basic = 0
# kwh = int(input('전기 사용량을 입력하세요.'))

# if kwh <= 200:
#     price = 99.3
#     basic = 910
# elif kwh <= 400:
#     price = 187.9
#     basic = 1600
# else:
#     price = 280.6
#     basic = 7300
# total = ((kwh * price) + basic)
# print(f'사용량에 따른 요금: {total}')


# import random       # 난수 발생 모듈

# ranNum = random.randint(1, 3)    # 1부터 3까지의 정수중에서 하나는 발생한다.

# myNum = int(input('1.가위  2.바위  3.보 를 선택하세요. '))

# if ranNum == 1 and myNum == 1:
#     print('무승부')

# elif ranNum == 1 and myNum == 2:
#     print('사용자 승')

# elif ranNum == 1 and myNum == 3:
#     print('컴퓨터 승')

# elif ranNum == 2 and myNum == 1:
#     print('컴퓨터 승')

# elif ranNum == 2 and myNum == 2:
#     print('무승부')

# elif ranNum == 2 and myNum == 3:
#     print('사용자 승')

# elif ranNum == 3 and myNum == 1:
#     print('사용자 승')

# elif ranNum == 3 and myNum == 2:
#     print('컴퓨터 승')

# elif ranNum == 3 and myNum == 3:
#     print('무승부')


# import random

# ranNum = random.randint(1, 3)

# myNum = int(input('1.가위 2.바위 3.보 를 선택하세요.'))


# if (ranNum == 1 and myNum == 2) or (ranNum == 2 and myNum == 3) or (ranNum == 3 and myNum == 1):
#     print('사용자 승')

# elif (ranNum == 3 and myNum == 2) or (ranNum == 1 and myNum == 3) or (ranNum == 2 and myNum == 1):
#     print('컴퓨터 승')

# elif ranNum == myNum:
#     print('무승부')

'''
사용자가 입력한 문자 메시지 길이에 따라서 SMS 또는 MMS의 발송을 결정하는 프로그램을 완성하시오
(단, 메시지 길이가 50 이하면 SMS 발송, 그렇지 않으면 MMS를 발송한다.)
'''

# str = 'hello'
# print(f'str: {str}')     # hello
# print(f'str length: {len(str)}') # 5
# print(f'str\'s length: {len(str)}')

# useMessage = input('메시지를 입력하세요. ')
# MsgLen = len(useMessage)

# if MsgLen <= 50:
#     print('SMS 발송!')
# else:
#     print('MMS 발송!')