def main_menu():
    words = ["python"]
    life = 10
    while True :
        x = int(input("1. 게임시작\n2. 랭킹보기\n3. 게임종료\n4. 옵  션\n선  택 : "))
        if x == 1 : # 게임 시작
            play_game(words, life)
        elif x == 2 :   #랭킹 확인
            rank()
        elif x == 3 :   #게임 종료
            break
        elif x == 4 :
            new_words, life = option()
            words.extend(new_words)
        else:   #잘못 입력
            print("1, 2, 3, 4 중에 입력해주세요.")
def option():
    new_words = []
    while True:
        option_choice = int(input("게임 옵션을 선택해주세요\n1. 단어 추가\n2. 난이도 조절\n3. 나가기\n선  택:"))
        if option_choice == 1:
            new_words = add_words(new_words)
        elif option_choice == 2:
            life = difficulty()
        elif option_choice == 3:
            break     
    return new_words, life
def difficulty():
        difficulty = int(input("난이도를 선택해주세요.\n1. 쉬움 : life 8\n2. 보통 : life 6\n3. 어려움 : life 4\n선  택 : "))
        if difficulty == 1:
            life = 10
        elif difficulty == 2:
            life = 7
        elif difficulty == 3:
            life = 4
        return life      
def add_words(new_words):
    while True:
        new_word = input("어떤 단어를 추가하시겠습니까? : ")
        if new_word.isalpha() == True:
            new_words.append(new_word)
            again_new_word = int(input("단어를 계속 추가하시겠습니까?\n1. 예\n2. 아니오\n: "))
            if again_new_word == 1 :
                print("단어를 추가합니다.")
            elif again_new_word == 2:
                break
            else:
                print("1,2 중에 선택해주세요.")
        else:
            print("영어 단어만 입력해주세요")
    return new_words
def play_game(words, life) :
        while True:
            import random # 내장 / 외장
            target = random.choice(words)
            right_written = ["_"]*len(target)
            wrong_written = ["없음"]
            life = 10          
            while True :
                right_written = " ".join(right_written)
                wrong_written = " ".join(wrong_written)
                print(f"단어: {right_written}\n남은 기회 : {life}\n입력한 글자 : {wrong_written}")
                right_written = right_written.split()
                wrong_written = wrong_written.split()
                answer = input("정답을 입력하세요 : ").strip().lower()
                if answer in right_written or answer in wrong_written :
                    print("이미 입력한 알파벳 입니다.")
                    continue
                elif answer.isalpha() == False:
                    print("알파벳을 입력해주세요.")
                    continue
                elif len(answer) != 1:
                    print("한 글자만 입력해주세요.")
                    continue
                if answer in target:
                    print("정답에 포함된 글자입니다.\n")
                    for i in range(len(right_written)):
                        if target[i] == answer:
                            right_written[i] = answer
                else:
                    print("틀렸습니다.\n")
                    life -= 1
                    if "없음" in wrong_written:
                        wrong_written.remove("없음")
                    wrong_written.append(answer)
                if list(target) == right_written :
                   again_choice = success(life)
                   if again_choice == 1 or again_choice == 2:
                       break 
                if life == 0: 
                    again_choice = fail()
                    break
            if again_choice == 2:
                break
def success(life):
    print(f"정답입니다! {life}회에 성공")
    name = input("닉네임을 입력해주세요 : ")
    record.append([life,name])
    record.sort()
    while True :
        again_choice = int(input("1. 게임 다시 시작하기\n2. 게임 종료\n : "))
        if again_choice == 1 or again_choice == 2:
            break
        else :
            print("1,2 중에 입력하여 주세요.")
    return again_choice
def fail():
    print("실패하셨습니다.", end="")
    while True:
        again_choice = int(input("다시 도전하시겠습니까?\n1. 예\n2. 게임종료 \n : "))
        if again_choice == 1 :
            break
        elif again_choice == 2 :
            print("메인 메뉴")
            break
        else :
            print("1, 2 중에 입력하여 주세요.")
    return again_choice
def rank() :
    if len(record) == 0:
        print("등록된 기록이 없습니다.")
    elif len(record) > 0:
        print("----명예의 전당----")
        for i in range(len(record)):
            print(f"{i+1}위 {record[i][1]} {record[i][0]}회")
            if i == 2:
                break
def login():
    t = 0
    while t < 3:
        user_id = input("ID를 입력해주세요 : ")
        user_pw = input("PW를 입력해주세요. : ")
        correct_account = {"ID" : "admin", "PW" : "1234"}
        if user_id == correct_account["ID"] and user_pw == correct_account["PW"]:
            main_menu()
            t = 3
        else:
            print(f"ID 혹은 PW가 틀렸습니다. 시도횟수가 {2-t}회 남았습니다.")
            t += 1


record = []
login()
print("게임을 종료합니다.")
