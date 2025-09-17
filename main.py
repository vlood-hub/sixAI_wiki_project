# Marvin
# Fabian
# Sebastian
# Andreas

""" GitHub Repository https://github.com/vlood-hub/sixAI_wiki_project.git """

### Features ###
# Error Handling
# AI Integration
# GUI
# Smart Search

####################################################################
############################# Code #################################
####################################################################

import user_input
import welcome
import wiki
import open_sixAi
import warnings
import textwrap
warnings.filterwarnings("ignore")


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
        text_edited_by_ai = open_sixAi.open_ai(wikipedia_text, wikipedia_title, level)
        #print(textwrap.fill(text_edited_by_ai, width = 80))
        print('Open AI Ergebnis')

        print()
        ask_user = input(welcome.user_input_nice(
            "Hast du es verstanden? j/n: "))
        if ask_user.lower() == "n":
            level -= 1
            if level < 1:
                new_explanation = input(welcome.user_input_nice(
                    "Das unterste Niveau wurde erreicht. Soll ich nochmal erklären? j/n: "))
                level = 1
                if new_explanation.lower() != "j":
                    break
            new_try = f"Dann versuche ich es nochmal mit Level {user_input.dict_menu[level]}..."
            welcome.print_box(new_try)
            continue
        ask_quiz = input(welcome.user_input_nice(
            "Willst du ein Quiz spielen? j/n: "))
        if ask_quiz.lower() == "j":
            welcome.print_box(["Jetzt kommt ein schöner Quiz."])
            break
        else:
            welcome.print_box(["Bye bye und schönen Tag!"])
            break

if __name__ == '__main__':
    main()
