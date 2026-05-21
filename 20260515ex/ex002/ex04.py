# CRUD
'''
C: Create 생성, 추가
R: Read   조회
U: UPdate 수정
D: Delete 삭제
'''

'''
딕셔너리(Drictionary) {key: value}
'''

# C: Create 생성, 추가
student = { '학번': 123456789,
            '이름': '홍길동', 
            '나이': 20,
            '성별': 'M',
            '연락처': '010 - 1234 - 5678' 
     

}

print(f'student: {student}')

# R: Read   조회
sNo = student['학번']
print(f'sNo : {sNo}')
print(f'sNo : {type(sNo)}')

# U: UPdate 수정
sName = student['이름']
print(f'sName : {sName}') # '홍길동'  > 홍길자

student['이름'] = '홍길자'
sName = student['이름']
print(f'sName : {sName}') # 홍길자

# D: Delete 삭제
del student['연락처']
print(f'student: {student}')

# keys(), values(), items
# keys(): 딕셔너리 자료형에서 키값들만 몽땅 뽑는다. 뽑은 키들은 리스트와 비슷한 데이터 타입이다.
keys = student.keys()
print(f'keys: {keys}')
print(f'keys: {type(keys)}')

for key in keys:
    print(f'key: value = {key}: {student[key]}')

# values(): 딕셔너리에서 벨류값들만 몽땅 뽑는다. 뽑은 벨류들은 리스트와 비슷한 데이터 타입이다.
values = student.values()
print(f'values:{values}')
print(f'values:{type(values)}')

for value in values:
    print(f'value: {value}')

items = student.items()   # key % value
print(f'items: {items}')  # dict_items([('학번', 123456789), ('이름', '홍길자'), ('나이', 20), ('성별', 'M')])

for item in items:
    print(f'item: {item}')
    print(f'item[0], item[1]: {item[0]}, {item[1]}')
'''
item 튜플 => ('학번', 123456789) ==> item[0], item[1];

key, value = ('학번', 1234567689)
'''

for key, value in items:                   # 구조분해할당 문법
    print(f'key: value = {key}: {value}')

'''
key, value = ('학번', 1234567689)
'''
# 구조분해할당
a, b = (10, 20)
print(f'a: {a}, b: {b}')

c = (10, 20)
a = c[0]
b = c[1]
print(f'a: {a}, b: {b}')

# swapping ==> a: 20, b: 10
# temp = a
# a = b     # a: 20
# b = temp  # b: 10

# a, b = b, a

scores = [10, 20, 30, 40, 50, 60]
'''
a = 10
b = 20
c = [30, 40, 50, 60]
'''

a, b, *c = scores
print(f'a: {a}')
print(f'b: {b}')
print(f'c: {c}')

# quiz) 다음은 스포츠 센터 회원 정보를 나타낸 표이다.
# 표를 보고 파이썬을 이용해서 컨테이너 자료형으로 만드시오.
members = {'2019-052001': {'이름': '박찬호', '나이': 25, '성별': 'M', '연락처': '010 - 1234 - 5678','이용서비스': '헬스,수영',
                           '할인율': 0}
           
            }
print(members['2019-052001'])
print(members['2019-052001']['이름'])
print(members['2019-052001']['나이'])
print(members['2019-052001']['할인율'])
print(members['2019-052001']['이용서비스'].split()) # -> split 사용해서 리스트로 관리




'''
데이터란?
변수
연산자
제어문(조건문, 반복문)
컨테이너형 자료구조(list, tuple, dic)
'''

