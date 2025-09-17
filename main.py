# Marvin
# Fabian
# Sebastian
# Andreas


"""             Walkthrough Step-by-Step             """
# 1. Landing Page (interface)
#       - Welcome
#       - Erklärung / Regelnpythonpython
#       - made by ...
# 2. User choose a theme from wiki
#       - definiere den Input
#       -
# 3. Get theme from Wiki
#       - API von Wiki anschauen, alternative Begriffe abfragen
#       - exception wikipedia.exceptions.DisambiguationError(title, may_refer_to)
#           Exception raised when a page resolves to a Disambiguation page.

# pip install wikipedia

# 4. Der User entscheidet welches Thema er haben möchte - das geht ebenfalls über Ai
#       - maximal 5 Möglichkeiten
#       - ansonsten weitere 5 ...
# 5. Der User gibt das gewünschte Level ein
#       - 5 Level
# 6. User Input (2x) an Ai weitergeben
#       -
# 7. Ai bringt das Ergebnis zurück
#
# 8. Ai Interface ( Level + Ergebnis)
#
# 9. Nachfrage ob das Ergebnis in Ordnung ist
#       - Wenn Nein: Dann mach es leichter (-1 Level)
#       - Wenn Ja: Dann geh tiefer (+1 Level)    oder
#       - vor Exit nach Verwanden Artikeln fragen (maximal 5)
"""
JA --> dann wird gefragt ob man tiefer ins thema will
JA --> ein level höher
NEIN --> Programm beenden

NEIN --> dann wird das Level verringert un ein neuer Output ein level tiefer generiert"""


"""
GUI  -> Graphical User Interface
AI API -> Anbinden von Open AI
Wiki Anbindung -> schön machen und Exceptions anpassen
Grundidee Presentation schonmal erstellen --> nur noch nachtragen in zukunft
"""

####################################################################
############################# Code #################################
####################################################################

import user_input
import welcome
import wiki
import open_sixAi

def main():
    welcome.welcome_box()
    welcome.box_instructions()
    # input_user = user_input.input_user_data()
    # print(f'User input: {input_user}')
    while True:
        theme_str = user_input.user_theme()
        wiki_page = wiki.wiki_search(theme_str)
        if not wiki_page:
            continue
        else:
            break
    # print(wiki_page.url)

    level = user_input.user_level()
    wikipedia_title = wiki_page.title
    wikipedia_text = wiki_page.content
    while True:
        #text_edited_by_ai = open_sixAi.open_ai(wikipedia_text, wikipedia_title, level)
        #print(text_edited_by_ai)
        print('Open AI Ergebnis')
        # summary = get_summary(input_user)

        # text = 'Open AI Ergebnis'
        # welcome.print_box(text)

        print()
        ask_user = input("Hast du es verstanden? j/n: ")
        if ask_user.lower() == "n":
            level -= 1
            if level < 1:
                new_explanation = input(
                    "Das unterste Niveau wurde erreicht. Soll ich nochmal erklären? j/n: ")
                if new_explanation.lower() != "j":
                    break
                print("Dann versuche ich es nochmal...")
            continue
        ask_quiz = input("Will du ein Quiz spielen? j/n: ")
        if ask_quiz.lower() == "j":
            print("Startet quiz!")
            break
        else:
            print("Bye bye und schönen Tag!")
            break

if __name__ == '__main__':
    main()
