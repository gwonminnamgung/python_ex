# 리스트 정렬
'''
sort() 함수는 리스트의 아이템을 정렬하는데 사용합니다.
reverse 옵션이 False면 오름차순(ASC), True면 내림차순(DESC)으로 정렬합니다
'''

# numbers =[5, 1, 3, 4, 2, 6]
# print(f'numbers:{numbers}') # [5, 1, 3, 4, 2, 6]

# # 오름차순(ASC)
# numbers.sort() # == numbers.sort(reverse=False)
# print(f'numbers:{numbers}') # [1, 2, 3, 4, 5, 6]

# # 내림차순(DESC)
# # numbers.sort(reverse=True)
# # print(f'numbers:{numbers}') # [6, 5, 4, 3, 2, 1]

# korean =  ['다','가','마','하','카'] 
# print(f'korean:{korean}')

# korean.sort()     
# print(f'korean:{korean}') # 

# korean.sort(reverse=True) 
# print(f'korean:{korean}') # ['하','카','마','다','가'] 

# # quiz) 회의 참석자 정렬하기
# # 다음은 회의 참석자 명단입니다. 참석자 명단을 오름차순과 내림차순으로 정렬해봅시다.
# names = ['홍길동', '김길동', '이길동', '박길동', '정길동']
# names.sort()
# print(f'names: {names}')

# names.sort(reverse=True)
# print(f'names: {names}')


# # 리스트 순서 뒤집기
# # reverse() 함수를 이용하면 리스트의 아이템을 역순으로 뒤집을 수 있습니다.
# vegetables = ['당근', '오이', '양파', '감자', '고구마']
# vegetables.reverse()
# print(f'vegetables: {vegetables}') # ['고구마', '감자', '양파', '오이', '당근']



# # 리스트 순서 슬라이싱 ★★★★★ X 100000
# # 슬라이싱이란, 리스트에서 필요한 부분의 아이템만 뽑아내는 것을 말합니다.
# animals = ['호랑이','사자','곰','여우','늑대']
# print(f'animals: {animals}') # ['호랑이','사자','곰','여우','늑대']
'''
         |1-----------3|
['호랑이','사자','곰','여우','늑대']
'''
# animals[1:4]                          # 마지막 값 + 1한다
# print(f'animals[1:4]:{animals[1:4]}') # ['사자','곰','여우']
# print(f'animals: {animals}')          # ['호랑이','사자','곰','여우','늑대'] 기존 정보가 훼손되지 않는다.

# sliceAnimals = animals[1:4]            
# print(f'sliceAnimals: {sliceAnimals}') # ['사자','곰','여우'] ,<- 이것만 출력되는 변수가 생긴거다 

# #[n:m] : n 인덱스부터 m(m-1) 인덱스 까지의 아이템을 슬라이싱 (추출)한다.

# animals = ['호랑이','사자','곰','여우','늑대']
# print(f'{animals[:3]}') # ['호랑이','사자','곰'] 
# # 인덱스 0부터 2(3-1)까지의 아이템 슬라이싱

# print(f'{animals[3:]}') # ['여우','늑대']
# 인덱스 3부터 끝까지 아이템 슬라이싱


# # 뒤에서 2개의 아이템을 슬라이싱
# animals = ['호랑이','사자','곰','여우','늑대']

# print(f'{animals[len(animals)-2:]}') # ['여우','늑대']

# print(f'{animals[:-1]}') # ['호랑이', '사자', '곰', '여우'] 맨 뒤에 있는 인덱스가 빠진다 

# print(f'{animals[1:-1]}') # ['사자', '곰', '여우']

# print(f'{animals[::2]}') # ['호랑이', '사자', '곰', '여우', '늑대']
#                          # ['호랑이', '곰', '늑대']
# # 2칸씩 건너뛰는 step이다

# # quiz) 다음 리스트를 보고 답하시오
# alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
# # # 1 alphabet 리스트를 역순으로 출력하시오.
# alphabet.reverse()
# print(f'alphabet: {alphabet}') # ['j', 'i', 'h', 'g', 'f', 'e', 'd', 'c', 'b', 'a']

# #2 다음 요구사항에 맞게 alphabet 리스트를 슬라이싱하시오.
'''
 - 인덱스 2부터 5까지의 아이템을 출력하시오.
 - 인덱스 0부터 4까지의 아이템을 출력하시오.
 - 인덱스 3부터 7까지의 아이템을 출력하시오.
 - 인덱스 5부터 끝까지의 아이템을 출력하시오.
 - 인덱스 3부터 8까지의 아이템을 출력하시오.
'''
# alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
# # 인덱스 2부터 5까지의 아이템을 출력하시오.
# print(f'{alphabet[2:6]}') #  ['c', 'd', 'e', 'f']
# # 인덱스 0부터 4까지의 아이템을 출력하시오.
# print(f'{alphabet[:5]}')  #  ['a', 'b', 'c', 'd', 'e']
# # 인덱스 3부터 7까지의 아이템을 출력하시오.
# print(f'{alphabet[3:8]}') #  ['d', 'e', 'f', 'g', 'h']
# # 인덱스 5부터 끝까지의 아이템을 출력하시오.
# print(f'{alphabet[5:]}')  #  ['f', 'g', 'h', 'i', 'j']
# # 인덱스 3부터 8까지의 아이템을 출력하시오.
# print(f'{alphabet[3:9]}') #  ['d', 'e', 'f', 'g', 'h', 'i']
# # 뒤에서 4개 아이템을 출력하시오
# print(f'{alphabet[len(alphabet)-4:]}') # ['g', 'h', 'i', 'j']
# print(f'{alphabet[-4:]}')              # ['g', 'h', 'i', 'j']
# # ==


# # 1.숫자 5개를 리스트에 저장한 뒤 가장 큰 숫자 출력하기
# numbers = [3, 7, 1, 9, 5]
# print(f'가장 큰 숫자는: {numbers[-1]}')
# print(f'가장 큰 숫자는: {numbers[len(numbers)-1]}')

# # 2. 사용자에게 숫자 입력받아서
# # 1부터 입력한 숫자까지 합계 출력하기 ( 5 )
# input_number =  int(input('숫자를 입력하세요.: '))
# result = 1
# for num in range(1, input_number + 1):
#     result *= num
# print(f'총 합계는: {result}')




# # 3. 리스트에 있는 숫자 중 짝수만 출력하기
# numbers = [1,2,3,4,5,6]
# for num in numbers:
#     if num % 2 == 0:
#        print(f'{num}은 짝수!')

# print(numbers[::2])


# # 4. 리스트 숫자를 오름차순 정렬하기
# numbers = [5,1,7,3]
# numbers.sort(reverse=False)
# print(numbers)
# # 5. 리스트 숫자를 내림차순 정렬하기
# numbers = [5,1,7,3]
# numbers.sort(reverse=True)
# print(numbers)

# # 6. 리스트 안 숫자의 평균 구하기  numbers = [10,20,30]
# numbers = [10, 20, 30]

# total = 0
# for num in numbers:
#     total += num  # 누적 합계

# average = total / len(numbers)
# print(f"평균: {average}")

# # 7. 리스트에서 가장 작은 숫자 찾기 (min() 사용 금지)
# nums = [5, 9, 1, 4, 6]
# # [str(i) for i in nums]
# nums.sort()
# print(nums[0])
# # 7. 리스트에서 가장 큰 숫자 찾기 (min() 사용 금지)
# nums.reverse()
# print(nums[0])

# # 8. 1부터 100까지 숫자 중
# # 3의 배수와 5의 배수 출력하기  + 최소 공배수 구하기
# lcm = 0
# for i in range(1,101):
#     lcm = 0
#     if i % 3 == 0 and i % 5 == 0:
#         print(f'i : {i}')
#         if lcm == 0:
#             lcm = i
            
# print(f'3과 5의 최소공배수는: {lcm}')

# # 9. 사용자가 입력한 숫자를 리스트에 저장하다가
# # 0 입력하면 종료 후 리스트 출력하기

#  input_number = int(input('숫자를 입력하세요: '))
# nums = []
# nuNumbers = nums.append(input_number) 
# while True:
#     input_number= int(input('숫자를 입력하세요(0입력시 종료): '))            
#     if input_number == 0:
#         break
        
# print(f'nums(현재까지 입력한 숫자): {nums}')               

# # 1. 빈 리스트를 먼저 준비합니다.
# nums = []

# while True:
#     # 2. 반복문 안에서 계속 숫자를 입력받습니다.
#     input_number = int(input('숫자를 입력하세요(0입력시 종료): '))            
    
#     # 3. 사용자가 0을 입력하면 그 즉시 탈출(종료)합니다.
#     if input_number == 0:
#         break
        
#     # 4. 0이 아니라면 입력받은 숫자를 리스트에 차곡차곡 추가합니다.
#     nums.append(input_number) 
        
# # 5. 최종 결과 출력
# print(f'nums(현재까지 입력한 숫자): {nums}')


