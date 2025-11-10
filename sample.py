# 제 로컬에서 비밀번호가 바뀌지 않아서 RootUser로 설정하였습니다

import pymysql

# 함수 이름 : insertProfessor
# 기능 : 교수 정보(번호, 이름, 직급, 학과)를 입력받아 professor 테이블에 삽입
# 파라미터 : 없음
# 반환값 : 없음
def insertProfessor():
    while True:
        pno = input("번호: ")
        if pno == "":
            break
        pname = input("이름: ")
        position = input("직급: ")
        dept = input("학과: ")

        sql = "INSERT INTO professor VALUES ('" + pno + "', '" + pname + "', '" + position + "', '" + dept + "')"

    try:
        cursor.execute(sql)

    except Exception as error:
        print(error)


# 함수 이름 : searchProfessor
# 기능 : professor 테이블의 모든 교수 정보를 조회하여 출력
# 파라미터 : 없음
# 반환값 : 없음
def searchProfessor():
    sql = "SELECT * FROM professor"
    print("번호\t\t\t이름\t\t\t직급\t\t\t학과")
    cursor.execute(sql)
    rows = cursor.fetchall()
    for row in rows:
        print(f"{row[0]:<10}{row[1]:<10}{row[2]:<10}{row[3]}")


# 함수 이름 : insertCourse
# 기능 : 강의 정보(번호, 이름, 학년, 학과)를 입력받아 course 테이블에 삽입
# 파라미터 : 없음
# 반환값 : 없음
def insertCourse():
    while True:
        cno = input("번호: ")
        if cno == "":
            break
        cname = input("이름: ")
        credit = input("학년: ")
        dept = input("학과: ")

        sql = "INSERT INTO course VALUES ('" + cno + "', '" + cname + "', '" + credit + "', '" + dept + "')"
    try:
        cursor.execute(sql)

    except Exception as error:
        print(error)


# 함수 이름 : searchCourse
# 기능 : course 테이블의 모든 강의 정보를 조회하여 출력
# 파라미터 : 없음
# 반환값 : 없음
def searchCourse():
    sql = "SELECT * FROM course"
    print("번호\t\t\t이름\t\t\t학년\t\t\t학과")
    cursor.execute(sql)
    rows = cursor.fetchall()
    for row in rows:
        print(f"{row[0]:<10}{row[1]:<10}{row[2]:<10}{row[3]}")


conn = pymysql.connect(host='localhost', user='root', password='RootUser', db='university', charset='utf8mb4')
cursor = conn.cursor()
# 교수 테이블 생성
professorInitSql = """create table professor(
                        pno char(7) NOT NULL,
                        pname varchar(20) NOT NULL,
                        position varchar(20),
                        dept varchar(20))"""

# 강의 테이블 생성
courseInitSql = """create table course(
                    cno char(4) NOT NULL,
                    cname varchar(30) NOT NULL,
                    credit INT,
                    dept varchar(20))"""

# 초기화
cursor.execute("set foreign_key_checks = 0")
cursor.execute("drop table if exists professor cascade;")
cursor.execute("drop table if exists course cascade;")
cursor.execute("drop table if exists lecture cascade;")
cursor.execute("set foreign_key_checks = 1")
cursor.execute(professorInitSql)
cursor.execute(courseInitSql)

print("0: 종료\n1: professor 레코드 삽입\n2: professor 레코드 검색\n3: course 레코드 삽입\n4: course 레코드 검색\n")
idx = 1
while True:
    print("기능을 선택하시오: ")
    idx = input()
    if idx == '0':
        break
    elif idx == '1':
        insertProfessor()
    elif idx == '2':
        searchProfessor()
    elif idx == '3':
        insertCourse()
    elif idx == '4':
        searchCourse()

conn.close()