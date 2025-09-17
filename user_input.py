import welcome

dict_menu = {1: "Kind",
             2: "Teenager",
             3: "Erwachsener",
             4: "Student",
             5: "Expert"
             }


def user_theme() -> str:
    while True:
        # theme input(f"{welcome.DARK_GREEN}→ ")
        theme = input(welcome.user_input_nice('Bitte geben Sie einen Suchbegriff ein: '))
        if len(theme.replace(' ', '')) > 1:
            break
    return theme


def print_user_level_menu() -> None:
    level_list = []
    for key, value in dict_menu.items():
        key_value = '['+str(key)+'] '+value
        level_list.append(key_value)
    welcome.info_box(level_list, alignment='left')


def user_level() -> int:
    level = None
    while True:
        print_user_level_menu()
        level_str = input(welcome.user_input_nice(
            f"Bitte wählen Sie einen Benutzerlevel [1 - {len(dict_menu)}]: "))
        try:
            level = int(level_str)
        except ValueError:
            val_err = f"Der Eingabewert soll eine Ganzzahl sein!"
            welcome.error_box(val_err)
            continue
        if level in dict_menu.keys():
            break
        else:
            lvl_err = f"Der Benutzerlevel {level_str} ist ungültig!"
            welcome.error_box(lvl_err)

    return level

