from updown.app import Updown_App
from rock.app import Rock_App
from hangman.app import Hangman_App

updown = Updown_App()
rock = Rock_App()
hangman = Hangman_App()

while True:
    game_choice = int(input("어떤 게임을 실행하시겠습니까?\n1. 업앤다운 게임\n2. 묵찌빠 게임\n3. 행맨 게임\n4. 게임 종료\n : "))
    if game_choice == 1:
        updown.run()
    elif game_choice == 2:
        rock.run()
    elif game_choice == 3:
        hangman.run()
    elif game_choice == 4:
        print("게임 종료")
        break
    else:
        print("잘못 입력하셨습니다.\n")