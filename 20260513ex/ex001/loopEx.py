# # quiz) 369 게임 만들기
# '''
# 친구들끼리 많이 하는 369 게임을 만들어 봅시다.
# 1부터 99까지 1씩 증가하면서 숫자에 3, 6, 9가 들어 있을 때마다 숫자와 함꼐
# '짝!'을 출력합니다.
# 6-> 짝!
# 33-> 짝!짝!
# 99-> 짝!짝!
# '''

for num in range(1,100):

    if num <= 9:       # 1의 단위
        if num % 3 == 0:
           print(f'{num},짝!')
        else:
           print(f'{num}')    

        
    else:                    # 10의 단위
        
            # 12 > 1,2 : 16> 1,6 : 99> 9,9
        printStr = str(num)
        firstNum = num // 10     # 15 > 15 // 10 -> 1
        secondNum = num % 10     # 15 > 15 % 10 -> 5, 30 > 0
  
        if firstNum % 3 == 0:
            
            printStr += ', 짝!'

        if secondNum % 3 == 0 and secondNum != 0:
            
            printStr += ', 짝!'
        print(f'{printStr}')

# quiz) 열차 교차 시간 알아내기
'''
대전역에는 3개 노선의 열차가 오전 9시부터 오후 6시까지 교차 운행한다.
3대의 열차가 교차하는 시간을 구해 열차 충돌 사고를 막으세요.
(단 매일 오전 9시에 한빚역에서 모든 열차가 출발한다).
-----------------------------------------------
A열차 : 첫 차 오전 9시 | 마지막 차 오후 6시 | 운행 간격 10분
B열차 : 첫 차 오전 9시 | 마지막 차 오후 6시 | 운행 간격 25분
C열차 : 첫 차 오전 9시 | 마지막 차 오후 6시 | 운행 간격 30분
'''
trainA = 10
trainB = 25
trainC = 30

# for n in range(1,541):
#     if n % trainA == 0 and n % trainB == 0 and n % trainC == 0:
#         print('trainA <->trainB<->trainC')
#         # print(9 + n // 60, end='')
#         # print('시', end='')
#         # print(n % 60, end='')
#         # print('분')
#         print(f'{9 + n // 60}시 {'00'if n % 60 == 0 else str(n % 60)}분')
#     elif n % trainB == 0 and n % trainC == 0:
#         # print('trainB <-> trainC')
#         # print(9 + n // 60, end='')
#         # print('시', end='')
#         # print(n % 60, end='')
#         # print('분')
#         print(f'{9 + n // 60}시 {'00'if n % 60 == 0 else str(n % 60)}분')
#     elif  n % trainC == 0 and n % trainA == 0: 
#         # print('trainC <-> trainA')
#         # print(9 + n // 60, end='')
#         # print('시', end='')
#         # print(n % 60, end='')
#         # print('분')
#         print(f'{9 + n // 60}시 {'00'if n % 60 == 0 else str(n % 60)}분')

# # quiz) 로그인 기능 만들기
# '''
# 시스템 관리자(administrator) 로그인 기능을 만들어 봅시다.
# 관리자가 암호를 입력하고 로그인을 시도할 때 암호가 틀렸다면 '암호를 다시 확인하세요!'를 출력하고
# 다시 암호를 물어봅니다. 
# 5회 이상 로그인에 실패하면 '로그인 실패!! 횟수 초과!!!' 메시지를 출력하고 종료합니다.
# 암호가 올바르다면 '로그인 됐습니다.'를 출력하고 종료합니다. 올바른 암호는 'dwac1234'입니다.  
# '''
# total = input('암호를 입력하세요!: ')
# ADMIN_PW = 'dwac1234'
# count = 1
# while True:

#     if count > 5:
#         print('로그인 실패!!횟수 초과!!! ')
#         break
#     inputPw = input('관리자 암호를 입력하세요. ')

#     if inputPw != ADMIN_PW:
#         print('X --> 암호를 다시 확인하세요. ')
#         count += 1
#     elif inputPw == ADMIN_PW:
#         print('O --> 로그인 됐습니다. ')
#         break

# quiz)
'''
사용자가 입력한 양수를 이용해 팩토리얼 값을 구하는 프로그램을 만드시오.
팩토리얼(factorial. !) n!은 1부터 양의 정수 n까지의 모든 정수를 곱한 값을 말한다.
(예를 들어 , 4!은 1X2X3X4 = 24이다.)
'''
# userIntegerData = int(input("양수 입력: "))
# result = 1
# for num in range(1, userIntegerData + 1):
#     result *=  num
# print(f'{userIntegerData}의 팩토리얼은{result}이다')    




# quiz)숫자 맞추기 게임을 만들자
'''
0부터 100사이의 난수를 발생시키고 사용자가 난수를 맞힐 때까지 계속해서 물어보는 게임을 만드시오. 
다음은 프로그램 개발에 필요한 요구사항이다.
--- 요구사항 ---
- 1부터 100까지의 난수를 발생시킨다.
- 사용자가 입력한 숫자가 난수와 일치하면 ‘정답입니다.’를 출력하고 게임을 종료한다.
- 사용자가 입력한 숫자가 난수와 일치하지 않으면 ‘틀렸습니다. 다시 입력하세요.’를 출력하고, 다시 물어본다.
- 기회는 10회로 제한한다. 만약 열 번을 넘어가면 ‘게임에 졌습니다.’를 출력하고 게임을 종료한다.
- 사용자가 틀릴 때마다 사용자가 입력한 숫자와 난수를 비교해서 크고, 작음을 출력한다. 
- 게임이 종료하기 전 난수를 출력한다. 
'''
# import random

# # 1. 1부터 100까지의 난수 발생
# num = random.randint(1, 100)

# # 2. 제한 기회 10회 설정
# life = 10

# print("★ 1부터 100 사이의 숫자 맞추기 게임을 시작합니다! (기회 10회) ★")

# while True:
#     # 기회를 모두 소진하면 게임 오버 (열 번을 넘어가면)
#     if life == 0:
#         print("\n게임에 졌습니다.")
#         break
    
#     print(f"남은 기회: {life}회")
    
#     # 사용자에게 숫자 물어보기
#     user_input = int(input("숫자를 입력하세요: "))
    
#     # 정답을 맞힌 경우
#     if user_input == num:
#         print("정답입니다.")
#         break
        
#     # 틀린 경우
#     else:
#         print("틀렸습니다. 다시 입력하세요.")
        
#         # 난수와 비교하여 크고 작음 출력
#         if user_input > num:
#             print(f"힌트: 입력한 숫자({user_input})은 정답보다 큽니다.")
#         else:
#             print(f"힌트: 입력한 숫자({user_input})은 정답보다 작습니다.")
            
#         # 틀릴 때마다 기회 1씩 감소
#         life -= 1

# # 3. 게임이 종료하기 전 정답 난수 출력
# print(f"정답 난수: {num}")


# # or

# import random
# randomNum = random.randint(1, 100)

# userNum = int(input('1~100의 숫자를 입력하세요. '))
# count = 1
# while True:
#     if randomNum == userNum:
#         print('정답입니다.')
#         break

#     elif randomNum < userNum:
#         print('틀렸습니다. 다시 입력하세요.DOWN ')
#     else:
#         print('틀렸습니다. 다시 입력하세요.UP')
    
    
#     userNum = int(input('1~100의 숫자를 입력하세요. '))
#     count += 1
    
#     if count > 10:
#         print('게임에 졌습니다.')
#         break
# print(f'randomNum: {randomNum}')

# quiz) 다음 요구조건을 참고하여 가로와 세로 길이의 변화에 따른 사각형의 넓이를 구하는 프로그램을 만드시오.
'''
 - 가로 길이는 1부터 2의 배수로 증가한다. #(1, 2, 4, 6, 8, 10....)
 - 세로 길이는 1부터 3의 배수로 증가한다.  #(1, 3, 6, 9....)
 - 사각형의 넓이가 150 보다 크면 프로그램을 종료한다. 
 - 가장 작은 사각형과 가장 큰 사각형의 넓이를 출력한다.
'''
# 초기 가로, 세로 길이 설정
w = 1
h = 1

# 최소, 최대 넓이 설정
min_area = w * h
max_area = 0

# 몇 번째 반복인지 세어줄 변수
cnt = 1

while True:
    area = w * h
    
    if area > 150:
        break
        
    max_area = area
    
    # 가로, 세로 길이를 순서(cnt)에 맞춰 계산해서 바로 변경
    # cnt가 1, 2, 3, 4로 늘어남에 따라 규칙대로 증가합니다.
    w = cnt * 2
    h = cnt * 3
    
    # 순서 하나씩 올리기
    cnt += 1

    # 최종 결과 출력
print(f"가장 작은 사각형의 넓이: {min_area}")
print(f"가장 큰 사각형의 넓이: {max_area}")

# # # or 

# # 초기값
# width = 1
# height = 1
# # 가장 작은 사각형 넓이
# minArea = width * height 
# # 가장 큰 사각형 넓이
# maxArea = width * height

# while True:
#     area = width * height # 사각형 넓이
#     print(f'가로: {width}, 세로: {height}, 넓이: {area}')

#     # 1. 150보다 크면 넓이를 기록하지 않고 즉시 종료
#     if area > 150:        
#         break
        
#     # 2. 최소 넓이 갱신 (처음 1 외에 더 작은 값이 없으므로 통과)
#     if area < minArea:
#         minArea = area

#     # 3. 최대 넓이 갱신 (오류 수정: area > maxArea 로 변경)
#     if area > maxArea:    
#         maxArea = area
        
#     # 4. 가로 길이 규칙 변경 (1 -> 2 -> 4 -> 6 -> 8...)
#     if width == 1:  
#         width = 2
#     else:           
#         width += 2

#     # 5. 세로 길이 규칙 변경 (1 -> 3 -> 6 -> 9 -> 12...)
#     if height == 1:  
#         height = 3 
#     else:
#         height += 3  

# print(f'가장 작은 넓이: {minArea}')
# print(f'가장 큰 넓이: {maxArea}')


