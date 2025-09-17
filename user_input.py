import welcome

def user_theme() -> str:
    while True:
        theme = welcome.input_box('Bitte geben Sie einen Suchbegriff ein: ')
        if len(theme.replace(' ', '')) > 1:
            break
    return theme


dict_menu = {1: "Kind",
             2: "Teenager",
             3: "Erwachsener",
             4: "Student",
             5: "Expert"
             }

def print_user_level_menu() -> None:
    level_list = []
    for key, value in dict_menu.items():
        # print(f"[{key}] {value}")
        key_value = '['+str(key)+'] '+value
        level_list.append(key_value)
    welcome.info_box(level_list)


def user_level() -> int:
    level = None
    while True:
        print_user_level_menu()
        level_str = input(f"Bitte wählen Sie einen Benutzerlevel [1 - {len(dict_menu)}]: ")
        try:
            level = int(level_str)
        except ValueError:
            #print(f"Der Eingabewert: {level_str} soll eine Ganzzahl sein!")
            val_err = f"Der Eingabewert soll eine Ganzzahl sein!"
            welcome.error_box(val_err)
            continue
        if level in dict_menu.keys():
            break
        else:
            #print(f"Der Benutzerlevel: {level_str} ist ungültig!")
            lvl_err = f"Der Benutzerlevel {level_str} ist ungültig!"
            welcome.error_box(lvl_err)

    return level

