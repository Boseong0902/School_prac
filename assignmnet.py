# 함수 이름 : getTwoNumbers()
# 기능 : 두 실수를 입력받아서 반환한다
# 파라미터 : x
# 반환값 : 두 실수의 값
def getTwoNumbers():
    # 두 실수 입력받아서 operand1, operand2에 저장 후 반환한다
    operand1, operand2 = input("실수 두개를 입력하시요: ").split()
    return float(operand1), float(operand2)

# 함수 이름 : getCalcTwoNumbers(a, b)
# 기능 : 인자로 전달된 두 실수의 차를 구한 후 출력한다
# 파라미터1 : float operand1 -> 첫 번째 실수
# 파라미터2 : float operand2 -> 두 번째 실수
# 반환값 : 두 실수의 차
def getCalcTwoNumbers(operand1, operand2):
    # operand1이 operand2보다 크면 operand1 - operand2를 출력
    if operand1 > operand2:
        print("두 실수의 차: ", operand1 - operand2)
    # operand2가 operand1보다 크면 operand2 - operand1를 출력
    else:
        print("두 실수의 차: ", operand2 - operand1)

# 함수 이름 : getTwoStrings()
# 기능 : 두 문자열을 입력받아서 반환한다
# 파라미터1 : string s1 -> 첫 번째 문자열
# 파라미터2 : string s2 -> 두 번째 문자열
# 반환값 : 두 실수의 차
def getTwoStrings():
    # 두 문자열을 입력받아서 각각 s1, s2에 저장후 반환
    s1 = input("첫번째 문자열을 입력하시오: ")
    s2 = input("두번째 문자열을 입력하시오: ")
    return s1, s2

# 함수 이름 : getSentenceTwoStrings(s1, s2)
# 기능 : 인자로 전달된 두 문자열의 순서를 바꾼 후, 3개의 공백을 추가한 문자열을 생성하여 출력한다
# 파라미터1 : String s1 -> 첫 번째 문자열
# 파라미터2 : String s2 -> 두 번째 문자열
# 반환값 : 두 실수의 차
def getSentenceTwoStrings(str1, str2):
    # 인자로 전달된 두 문자열의 순서를 바꾼 후, 3개의 공백을 추가한 문자열을 생성하여 출력
    print("합쳐진 문자열 : " + str2 + "   " + str1)


# main
# 기능: 두 실수를 입력받은 후, 더 큰 값에서 작은 값을 뺀 실수값 출력
operand1, operand2 = getTwoNumbers() # 두 실수를 operand1, operand2에 입력받는다
getCalcTwoNumbers(operand1, operand2) # 인자로 받은 두 실수의 차이를 계산하여 출력한다

# 기능: 두 문자열을 입력받고, 순서를 바꾼 후, 공백 3개를 추가하여 출력
str1, str2 = getTwoStrings() # 두 문자열을 s1, s2에 각각 입력받는다
getSentenceTwoStrings(str1, str2) # 두 문자열의 순서를 바꾼 후, 3개의 공백을 추가하여 출력한다
