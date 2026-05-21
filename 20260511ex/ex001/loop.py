# 반복문(for문 & wile문)
 # for문: ~ 하는 동안 --> 횟수에 의한 반복
'''
for 변수 in 범위:
    실행구문
'''
# # 1~10까지의 정수를 출력 
# for 변수 in range(시작값, 끝값, 단계) # 범위를 지정하는 함수 -> range
# for 변수 in range(1, 10, 1): # (1,2,3,4,5,6,7,8,9,10)
# for 변수 in range(1, 11, 1): -> # 끝값을 10을 원한다면 11까지 써야한다.
# # 1~n까지의 정수 range(1, (n+1), 1):
#     # 실행구문   

# for 변수 in range(1, 11, 1):
#     print('hello')

# for num in range(1, 11, 1):
#     print(f'{num} : hello')


# 0부터 10까지의 정수를 출력
# for num in range(0,11,1):
#     print(f'num : {num}')

# range() 간략화 - 단계가 꼭! 1인 경우 단계를 생략할 수 있다.
#  for num in range(0,11,):
#      print(f'num : {num}')

# range() 간략화 - 단계가 생략되고 시작이 0이면 시작도 생략 가능하다.
# for num in range(11): # == range(0, 11, 1)
#     print(f'num : {num}')

# quiz) 2~8사이의 짝수 출력하기
# for num in range(2, 9, 2):
#     print(f'num : {num}')

# # quiz) 2~8사이의 짝수 출력하기
# for num in range(1, 16):
#     if num <= 8:
#         if num % 2 == 0:
#             print(f'num : {num}')

# for num in range(1, 16):
#     if (num <= 8) and (num % 2 == 0):
#             print(f'num : {num}')

# # quiz) 사용자가 입력한 횟수만큼 '메일 발송!' 문자열 출력하기
# number = int(input('숫자를 입력해주세요: '))
# for mail in range(number):
#       print('메일발송!')

# #1~10 사이의 정수를 출력하되, 정수가 3의 배수이면 '3의 배수!' 출력하기
# for num in range(1,11,1):
#     if num % 3 == 0:
#         print('3의배수!')
#     else:
#         print(f'{num}')

# for i in range(1, 11):
#     print('3의 배수!' if (i % 3 == 0) else i)
    
# 사용자가 원하는 구구단을 입력하면 해당 구구단을 출력하자!
# userInputData = int(input("출력할 구구단 입력: "))
# for dd in range(1, 10):
#    resultStr = f"{userInputData} x {dd} = {userInputData * dd}"
#    print(resultStr)


# userInputData =  = int(input("출력할 구구단 입력: "))
# for dd in range(10):
#    if dd != 0:
#     resultStr = f"{userInputData} x {dd} = {userInputData * dd}"
#    print(resultStr)

# quiz) 1~10까지 정수의 합 출력하기
# total = 0
# for i in range(1, 11):
#     total += i
# print('1부터 10까지의 합:', total)

# userInputInteger = int(input('정수 입력: '))
# total = 0
# for i in range(1, 11):
#     total += i
# print(f'1부터 {userInputIntege}까지의 합: {total}')

# # quiz)
# # for문을 이용해서 1~100까지 정수 중에서
# # 3과 7의 공배수와 최소공배수를 출력하시오.
# lcm = 3 * 7
# print(f"최소공배수: {lcm}")
# print("1~100 사이의 공배수:")

# # 0을 제외하고 lcm부터 시작해서 lcm만큼 건너뜁니다.
# for i in range(lcm, 101, lcm):
#     print(i)

# minNum = 0

# for num in range(1, 101):
#     if num % 3 == 0 and num % 7 == 0:
#         print(f'3과 7의 공배수: {num}')
#         if minNum == 0: minNum = num
# print(f'3과 7의 최소공배수: {minNum}')

# range() 함수 정리
# 단계가 감소하는 경우 range(10, 0, -1) -> 10 ~ 1 (9,8,7,6,5,4,3,2,1)




# 문자열을 이용한 for문(★★★★★)
'''
지금까지 이터러블에 range() 함수를 이용한 예를 살펴봤습니다.
그런데 이터러블에는 다음과 같이 문자열도 이용할 수 있습니다.
'''

# for ch in 'Hello':
#     print(f'ch: {ch}')

# for ch in 'Hel            lo':
#     print(f'ch: {ch}')


# # 50보다 작은 7의 배수를 출력하는 프로그램을 만들자
# for num in range(1,51):
#     if num % 7 == 0:
#         print(f'50보다 작은 7의 배수는: {num}')





# # while문: ~ 하는 동안 --> 조건에 의한 반복
# num = 1  # 2 # 3 # 4
# while num < 5:
#     print(num)
#     num += 1

# num = 1 # 1 # 1 # 1 ..... 
# while num < 5:
#     print(num)

# num = 1

# while num <= 10:
#     print(f'num: {num}')
#     num += 1
    

# quiz) 1~30까지의 정수 중 홀수와 짝수를 구분하여 출력하기

# num = 1 # 시작(초기값 설정)
# while num < 31:     # 조건식(끝)

#     if num % 2 == 0:
#         print(f'{num}은 짝수!')
#     else:
#         print(f'{num}은 홀수!')
#     num += 1 # 단계


# # quiz) 구구단 전체 (2,3,4...9단)    
# dan = 2
# while dan <= 9:
#      print(f"--- {dan}단 ---")
#      num = 1
#      while num <= 9:
#           print(f"{dan} x {num} = {dan * num}")
#           num += 1
#      dan += 1


# num1 = 1
# while num1 < 10:

#     num2 = 2
#     str =''
#     while num2 < 10:
#         str += f'{num2} X {num1} = {num2 * num1}\t' # 2 x 1 = 2 3 x 1 = 3...... 
#         num2 += 1

#     print(str)

#     num1 += 1

# # quiz) while문과 if문을 이용해서 0~100까지 정수 중 3과 8의 공배수와 최소공배수 출력하기
# num = 0
# lcm = 3 * 8
# print(f'3과 8의 최소공배수는{lcm}')
# while num < 101:
#     if num != 0 and(num % 3 == 0) and (num % 8 == 0):
#         print(f'3과 8의 공배수는 {num}')
    

#     num += 1

# num = 1
# minNum = 0

# while num <= 100:
#     if num % 3 == 0 and num % 8 == 0:
#         print(f'3과 8의 공배수는 {num}')   
#         if minNum == 0:       # 최초로 들어온 값이 고정된다.(변경 되지 않음)
#             minNum = num
#     num += 1  
# print(f'3과 8의 최소공배수는 {minNum}')



# # 반복문 내 실행 제어(continue, break)
# # continue :
# # 반복문에 continue 키워드를 사용하면 이후 실행을 생략하고 다시 반복문의 처음으로 돌아갑니다.
# # continue를 이용해서 1부터 10까지의 정수 중 홀수만 출력하는 프로그램을 만들어 봅시다.
# for num in range(1,11):
#     if num % 2 == 0:
#         continue
#     print(f'num: {num}')


# # break:
# # 반복문에서 break 키워드를 만나면 '실행을 중단하고 반복문을 빠져나옵니다.'
# # 1부터 10까지의 정수를 더하되, 결과가 30 이상이 될 때 정수를 찾는 프로그램을 만들어봅시다.

# num = 1
# sum = 0

# while num < 11:
#     sum += num
#     if sum >= 30:
#         print(f'num: {num}') 
#         break
#     num += 1

# pass 키워드
# for num in range(1, 10):
#     pass

#quiz)
'''
삼각형의 넓이 구하기
가로와 세로 길이의 변화에 따른 삼각형의 넓이를 구하는 프로그램을 만들어 보자.
단 가로 길이는 1부터 2의 배수로 증가하고
세로 길이는 1부터 3의 배수로 증가하며,
삼각형의 넓이가 150보다 크면 프로그램을 종료한다.
'''

# count = 1
# maxArea = 150

# while True:
#     result = ((count * 2) * (count* 3)) / 2
#     if result > 150: break
#     print(f'삼각형의 넓이는 : {result}')
#     count += 1

