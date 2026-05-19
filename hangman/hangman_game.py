import random

class HangManGame:
    def __init__(self):
        self.words = ["python"]
        self.tries = 0

    def hangman(self):
        print(f"\n단어:{" ".join(self.right_written)}")
        print(f"남은 기회: {self.life}")
        print(f"틀린 글자 : {",".join(self.wrong_written) if self.wrong_written else '없음'}")
        answer = input("정답을 입력하세요 : ").strip().lower()
        if answer in self.right_written or answer in self.wrong_written or answer.isalpha() == False or len(answer) != 1:
            print("잘못 입력하셨습니다.")
            return
        if answer in self.target:
            print("정답에 포함된 글자입니다.\n")
            for i in range(len(self.right_written)):
                if self.target[i] == answer:
                    self.right_written[i] = answer
        else:
            print("틀렸습니다.\n")
            self.life -= 1
            self.wrong_written.append(answer)      

    def play(self, new_words, set_life):
        self.words.extend(new_words)
        print("행맨게임 시작!")
        while True:
            self.target = random.choice(self.words)
            self.right_written = ["_"]*len(self.target)
            self.wrong_written = []
            self.life = set_life
            while True:
                self.hangman()
                if list(self.target) == self.right_written:
                    print(f"정답입니다! 남은 목숨: {self.life}")
                    nickname = input("닉네임을 입력하세요: ")
                    return nickname, self.life
                if self.life == 0:
                    return None, None
                