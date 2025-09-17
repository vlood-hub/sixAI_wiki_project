import wikipedia
import welcome

MAX_WIKI_SEARCH_RESULTS = 10
WIKI_LANGUAGE = 'de'


def wiki_menu(wiki_results):
    while True:
        wiki_list = []
        for i, page in enumerate(wiki_results):
            #print(f"[{i + 1}] {page}")
            key_value = '[' + str(i+1) + '] ' + page
            wiki_list.append(key_value)
        welcome.info_box(wiki_list)

        idx_str = input("Bitte wählen Sie ein Thema aus: ")
        try:
            idx = int(idx_str)
        except ValueError:
            #print(f'{idx_str} ist keine Ganzzahl!')
            val_err = f'{idx_str} ist nicht in der Liste!'
            welcome.error_box(val_err)
            continue
        if idx >= len(wiki_results) + 1 or idx < 0:
            is_err = f'Diese Auswahl existiert nicht!'
            welcome.error_box(is_err)
            #print(f'{idx_str} Diese Auswahl existiert nicht!')
            continue
        return idx


def wiki_search(theme_text):
    wikipedia.set_lang(WIKI_LANGUAGE)
    wiki_results = wikipedia.search(
        query=theme_text,
        results=MAX_WIKI_SEARCH_RESULTS,
        suggestion=False)

    # If the same search term appears in the list, it must
    # be removed from the list because otherwise the wikipedia page
    # raise an exception
    search_value = theme_text.lower().capitalize()
    if search_value in wiki_results:
        wiki_results.remove(search_value)

    if len(wiki_results) > 1:
        idx = wiki_menu(wiki_results)
    else:
        return None

    user_page = None
    try:
        user_page = wikipedia.page(
            title=wiki_results[idx - 1],
            auto_suggest=False,
            redirect=True)

    except wikipedia.exceptions.DisambiguationError as e:
        #print(f'Thema {theme_text} konnte nicht gefunden werden')
        dis_err = f'Thema {theme_text} konnte nicht gefunden werden'
        welcome.error_box(dis_err)
        return None
    except wikipedia.exceptions.PageError as e:
        #print(f'Thema {theme_text} konnte nicht gefunden werden')
        pag_err = f'Thema {theme_text} konnte nicht gefunden werden'
        welcome.error_box(pag_err)
        return None
    except wikipedia.exceptions.HTTPTimeoutError as e:
        #print('Timeout error, bitte check deine Internetverbindung!')
        tout_err = 'Timeout error, bitte check deine Internetverbindung!'
        welcome.error_box(tout_err)
        return None

    return user_page
