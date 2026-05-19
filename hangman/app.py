from .config import ADMIN_ID, ADMIN_PASSWORD, MAX_LOGIN_ATTEMPTS
from .login_manager import LoginManager
from .ranking_board import RankingBoard
from .hangman_game import HangManGame
from .option import Option


class Hangman_App:
    def __init__(self):
        self.login_manager = LoginManager(ADMIN_ID, ADMIN_PASSWORD,MAX_LOGIN_ATTEMPTS)
        self.ranking_board = RankingBoard()
        self.option = Option()
        self.new_words = []
        self.set_life = 10

    def print_menu(self):
        print()
        print("1. 게임 시작")
        print("2. 랭킹 보기")
        print("3. 옵션 변경")
        print("4. 게임 종료")

    def input_menu(self):
        while True:
            try:
                menu = int(input("메뉴를 선택하세요: "))
                return menu
            except ValueError:
                print("숫자만 입력해주세요.")

    def run(self):
        if not self.login_manager.login():
            return

        while True:
            self.print_menu()
            menu = self.input_menu()

            if menu == 1:
                game = HangManGame()
                nickname, life = game.play(self.new_words, self.set_life)
                if nickname is not None:
                    self.ranking_board.add_record(nickname, life)
                else:
                    print("실패하셨습니다!")

            elif menu == 2:
                self.ranking_board.show_ranking()

            elif menu == 3:
                self.new_words, self.set_life = self.option.run_option()

            elif menu == 4:
                print("프로그램을 종료합니다.")
                break

            else:
                print("잘못된 메뉴입니다.")