def clear_screen():
    print(chr(27) + "[2J", end="")


def user_input_nice(text):
    return f"{text}{DARK_GREEN}→ {RESET}"


def print_instructions():
    print("Choose a wiki theme and a Level! ")

# from userinterface import welcome_box, input_box, info_box, error_box

import re

# ANSI-Farben

RESET = "\033[0m"
WHITE = "\033[97m"
WHITE_BOLD = "\033[1;97m"
LIGHT_ORANGE = "\033[38;5;214m"
DARK_ORANGE = "\033[38;5;208m"
GREY = "\033[38;5;245m"
GREEN = "\033[38;5;46m"
DARK_GREEN = "\033[38;5;28m"
DARK_RED = "\033[38;5;160m"


# Hilfsfunktion
def visible_len(s):
    """Berechnet die sichtbare Länge ohne ANSI-Codes"""
    return len(re.sub(r'\033\[[0-9;]*m', '', s))


def print_box(message_lines, frame_color=GREY, content_colors=None, alingment = 'mid'):
    """Allgemeine Box-Ausgabe mit dynamischer Breite und Zentrierung"""
    if content_colors is None:
        content_colors = [GREY]*len(message_lines)
    width = max(visible_len(line) for line in message_lines) + 4
    top = frame_color + "╔" + "═"*(width-2) + "╗" + RESET
    bottom = frame_color + "╚" + "═"*(width-2) + "╝" + RESET
    print(top)
    for line, color in zip(message_lines, content_colors):
        line_len = visible_len(line)
        pad_total = width - 2 - line_len
        if alingment == 'mid':
            left_pad = pad_total // 2
            right_pad = pad_total - left_pad
        elif alingment == 'left':
            left_pad = 1
            right_pad = pad_total - left_pad
        else: # right
            left_pad = pad_total // 2
            right_pad = 1 - left_pad

        print(frame_color + "║" + RESET + " "*left_pad + color + line + RESET + " "*right_pad + frame_color + "║" + RESET)
    print(bottom)


#################### Willkommensbox ####################
def welcome_box():
    lines = [
        f"Willkommen bei {DARK_ORANGE}WikiSum{GREY} !",
        f"(eine App von {DARK_ORANGE}sixAI{GREY})",
        "",
        f"Dein smarter Helfer, ",
        f"der deine {LIGHT_ORANGE}Wikipedia Artikel{GREY} zusammenfasst.",
        "",
        f"Wähle dein Niveau und lass es dir von",
        f"dem integrierten {LIGHT_ORANGE}OpenAI Feature{GREY} erklären.",
        "Falls das Niveau zu anspruchsvoll war,",
        f"gehe einfach eins niedriger,",
        "bis du es endgültig verstehst.",
        f"Du wirst es für das {LIGHT_ORANGE}Quiz{GREY} brauchen ..."
    ]
    print_box(lines)


def box_instructions():
    lines = [f"{DARK_ORANGE}Beschreibung",
             f"1. Gib einen Suchbegriff ein",
             f"2. Wähle ein Thema aus der vorgeschlagenen Liste",
             f"3. Wähle einen Level, auf dem du eine von der KI generierte Erklärung"
             f" für zu deinem Thema ausgesuchten Artikel haben möchtest",
             f"4. Entscheide, ob du die Erklärung in einer anderen Schwierigkeitsstufe willst",
             f"5. Zum Schluss kannst du dein Verständnis mit einem Quiz überprüfen",
             f"                     Viel Spaß!!!                        "
             ]


    print_box(lines,alingment='left')

#################### Eingabebox ####################
def input_box(prompt):
    width = max(len(prompt) + 4, 30)
    top_line = GREY + "╔" + "═" * (width - 2) + "╗" + RESET
    bottom_line = GREY + "╚" + "═" * (width - 2) + "╝" + RESET
    prompt_line = GREY + "║ " + RESET + GREY + prompt + RESET
    prompt_line += " " * (width - 2 - visible_len(prompt) - 1) + GREY + "║" + RESET

    print(top_line)
    print(prompt_line)

    user_input = input(f"{GREY}║{RESET}{DARK_GREEN}→ {RESET}")

    print(bottom_line)
    return user_input

#################### ERROR-Box ####################
def error_box(error_reason, additional_lines=None):
    if additional_lines is None:
        additional_lines = []
    message_lines = [f"Fehler: {error_reason}"] + additional_lines
    content_colors = [DARK_RED] + [GREY]*len(additional_lines)
    print_box(message_lines, GREY, content_colors)


#################### Info-Box / Optionen ####################
def format_option(option_text):
    """Erster Teil vor ':' fett weiß, Rest normal"""
    if ']' in option_text:
        idx = option_text.index(']')
        first = WHITE_BOLD + option_text[:idx+1] + RESET
        rest = option_text[idx+1:]
        return first + rest
    return WHITE + option_text + RESET


def info_box(lst, alignment='mid'):
    # if additional_options is None:
    #     additional_options = []
    message_lines = [] #[f"Du hast eingegeben: {DARK_GREEN}{user_input}{RESET}"]
    # Optionen 1-3
    for opt in lst:
        if opt:
            message_lines.append(format_option(opt))
    # Weitere Optionen grau
    # for opt in additional_options:
    #     message_lines.append(GREY + opt + RESET)
    print_box(message_lines,alingment = alignment)

