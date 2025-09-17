""" GitHub Repository https://github.com/vlood-hub/sixAI_wiki_project.git """

### Features ###
# Error Handling
# AI Integration
# GUI guided user communication
# Smart Search

### packages to install: ###
#   - pip install wikipedia
#   - pip install openai
#   - pip install pygame

####################################################################
############################# Code #################################
####################################################################
import warnings
warnings.filterwarnings("ignore")
import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
import textwrap
import pygame
import user_input
import welcome
import wiki
import open_sixAi


def main():
    welcome.clear_screen()
    welcome.welcome_box()
    welcome.box_instructions()

    while True:
        topic_str = user_input.user_theme()
        wiki_page = wiki.wiki_search(topic_str)
        if not wiki_page:
            pag_err = f'Zum Thema {topic_str} konnte nichts gefunden werden!'
            welcome.error_box(pag_err)
            continue
        else:
            break

    level = user_input.user_level()
    wikipedia_title = wiki_page.title
    wikipedia_text = wiki_page.content
    while True:
        welcome.print_box(["Ich fasse es noch schnell zusammen..."])

        # modem dial-up
        pygame.mixer.init()
        #pygame.mixer.music.load("modem.mp3")
        #pygame.mixer.music.play(-1)
        text_edited_by_ai = open_sixAi.open_ai(wikipedia_text, wikipedia_title, level)
        pygame.mixer.music.stop()
        print(textwrap.fill(text_edited_by_ai, width = 80))
        #print('Open AI Ergebnis')

        print()
        ask_user = input(welcome.user_input_nice(
            "Hast du es verstanden? ja/nein: "))
        if ask_user.lower() != "ja":
            level -= 1
            if level < 1:
                new_explanation = input(welcome.user_input_nice(
                    "Das unterste Niveau wurde erreicht. Soll ich nochmal erklären? ja/nein: "))
                level = 1
                if new_explanation.lower() != "ja":
                    break
            new_try = f"Dann versuche ich es nochmal mit Level {user_input.dict_menu[level]}..."
            welcome.print_box([new_try])
            continue
        ask_quiz = input(welcome.user_input_nice(
            "Willst du ein Quiz spielen? ja/nein: "))
        if ask_quiz.lower() == "ja":
            welcome.print_box(["Okay, dann schnalle dich an."])
            multiple_choice_quiz, quiz_answers = open_sixAi.create_quiz(text_edited_by_ai)
            print(multiple_choice_quiz)
            #print(quiz_answers)

            user_answers = []
            print("Wähle A, B, C oder D für jede Frage:")
            for i in range(0, 4):
                while True:
                    quiz_user_input = input(welcome.user_input_nice(f"Antwort {i + 1}: "))
                    if quiz_user_input.capitalize() in "ABCD":
                        user_answers.append(quiz_user_input)
                        break

            correct_answers = 0
            for i, user_answer in enumerate(user_answers):
                if user_answer == quiz_answers[i]:
                    correct_answers += 1

            quiz_grades = {
                0: f"{correct_answers}/4 richtige Antworten.\nNote: F — Jeder Experte fängt bei Null an; wiederhole die Grundlagen, probiere noch eine Übungsrunde, und du wirst schnell Fortschritte sehen.",
                1: f"{correct_answers}/4 richtige Antworten.\nNote: D — Solider Start – konzentriere dich heute auf ein kniffliges Konzept und verwandle kleine Erfolge in Schwung.",
                2: f"{correct_answers}/4 richtige Antworten.\nNote: C — Du bist schon auf halbem Weg; schließe die Lücken mit einer kurzen Wiederholung und du steigst schnell auf.",
                3: f"{correct_answers}/4 richtige Antworten.\nNote: B — Super gemacht – mit einer kleinen Verfeinerung erreichst du perfekte Ergebnisse.",
                4: f"{correct_answers}/4 richtige Antworten.\nNote: A — Ausgezeichnet – festige dein Wissen, indem du jemand anderem eine Frage erklärst."
            }

            for i in range(len(quiz_answers)):
                if user_answers[i] == quiz_answers[i]:
                    user_answers[i] = f"{welcome.DARK_GREEN}{user_answers[i]}{welcome.RESET}"
                else:
                    user_answers[i] = f"{welcome.DARK_RED}{user_answers[i]}{welcome.RESET}"
            print(" ".join(user_answers))

            print(quiz_grades[correct_answers])
            break
        else:
            welcome.print_box(["Bye bye und schönen Tag!"])
            break

if __name__ == '__main__':
    main()
