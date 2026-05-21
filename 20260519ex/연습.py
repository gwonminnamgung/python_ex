'''
선생님이 몇 명일지 모르는 학생의 점수를 입력한다.
이때 학생 점수의 총합과 평균을 구하는 함수를 만들고 이를 이용하는 프로그램을 만들어보자!
'''
# flag = True
# studentScores = []

# def printScoresForStudent(scores):
#     if len(scores) == 0:
#         print('학생수가 0명이라 총점과 평균을 구할 수 없습니다.')
#     else:
#         totalScore = 0
#         for score in scores:
#             totalScore += score

#         # 💡 요 2줄을 else 칸막이 안으로 들여쓰기 해주면 0명일 때도 절대 안 터집니다!
#         print(f'총점: {totalScore}')
#         print(f'평점: {totalScore / len(scores)}')

# while flag:
#     selectedMenuNum = int(input('1.학생 점수 입력    2.종료'))
#     if selectedMenuNum == 1:
#         score = int(input('학생 점수 입력: '))
#         studentScores.append(score)
#     else:
#         flag = False

# # while문이 끝나면 정상적으로 이 함수가 실행됩니다!
# printScoresForStudent(studentScores)



# quiz) SMS와 MMS 구별하기
'''
문자를 보낼 때 100자 이하인 경우에는 단문 메시지(SMS)로 50원을 부과합니다. 그런데 100자를 
넘어가면 장문 메시지(MMS)로 변경되면서 100원이 부과됩니다. 단문과 장문을 구별해서 돈을 부
과하는 프로그램을 만들어봅시다. 
'''
# def sendUserMessage(str):
#     strLength = len(str)
#     print(f'사용자가 입력한 문자 길이: {strLength}')

#     if strLength <= 100:
#         print(f'SMS 발송 완료!')
#         print('50원 부가!')
#     else:
#         print(f'MMS 발송 완료!')
#         print('100원 부가')


# inputData = input('문자 입력')
# sendUserMessage(inputData)









# 팝콘 가격 (한 개당 5000원)
POPCORN_PRICE = 5000

# 최종 결제 금액을 저장할 공용 금고
total_pay = 0

# 팝콘 주문을 처리하고 금액을 누적하는 함수
def buy_popcorn():
    # 1. 외부의 total_pay를 이 함수 안에서 쓰겠다고 선언하세요!
    # 여기에 알맞은 코드 작성
    global total_pay
    # 2. total_pay에 팝콘 가격(POPCORN_PRICE)을 누적해서 더해주세요! (+= 사용)
    # 여기에 알맞은 코드 작성
    total_pay += POPCORN_PRICE
    print(f"🍿 팝콘 1개가 추가되었습니다. (현재 금액: {total_pay}원)")


# 무한 반복을 위한 스위치 변수
is_running = True

while is_running:
    # 메뉴 선택 받기 (아까 작성하신 selectedMenuNum처럼 이름을 지었어요!)
    selected_menu = int(input("1. 팝콘 구매    2. 결제 및 종료 : "))

    if selected_menu == 1:
        # 3. 위에서 만든 팝콘 구매 함수를 호출(실행)해 보세요!
        # 여기에 알맞은 코드 작성
        buy_popcorn()

    elif selected_menu == 2:
        # 4. 반복문이 멈추도록 스위치(is_running)를 꺼주세요!
        # 여기에 알맞은 코드 작성
        is_running = False
        print("주문을 종료합니다.")
        
    else:
        print("잘못된 번호입니다. 다시 선택해주세요.")

print('-' * 40)
# 5. 최종 결제 금액(total_pay)이 출력되도록 빈칸을 완성해 보세요!
print(f"총 결제하실 금액은 {total_pay}원입니다. 즐거운 관람 되세요!")
print('-' * 40)