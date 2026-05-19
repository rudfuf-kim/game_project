class Option:
    
    def __init__(self):
        self.new_words = []

    def show_option(self):
        print("1. 단어 추가")
        print("2. 난이도 조절")
        print("3. 나가기")
    
    def input_option(self):
        while True:
            try:
                option_choice = int(input(" : "))
                return option_choice
            except ValueError:
                print("숫자만 입력해주세요")

    def add_words(self):
        while True:
            new_word = input("어떤 단어를 추가하시겠습니까? : ")
            if new_word.isalpha() == True:
                self.new_words.append(new_word)
                again_new_word = int(input("단어를 계속 추가하시겠습니까?\n1. 예\n2. 아니오\n: "))
                if again_new_word == 1 :
                    print("단어를 추가합니다.")
                elif again_new_word == 2:
                    return self.new_words
                else:
                    print("1,2 중에 선택해주세요.")
            else:
                print("영어 단어만 입력해주세요")

    def difficulty(self):
        difficulty = int(input("난이도를 선택해주세요.\n1. 쉬움 : life 10\n2. 보통 : life 7\n3. 어려움 : life 4\n선  택 : "))
        if difficulty == 1:
            self.life = 10
        elif difficulty == 2:
            self.life = 7
        elif difficulty == 3:
            self.life = 4
        return self.life

    def run_option(self):
        while True:
            self.show_option()
            option_choice = self.input_option()
            if option_choice == 1:
                self.new_words = self.add_words()
            elif option_choice == 2:
                self.life = self.difficulty()
            elif option_choice == 3:
                return self.new_words, self.life
            else:
                print("잘못 입력하셨습니다.")
