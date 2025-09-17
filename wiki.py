import wikipedia
import welcome

MAX_WIKI_SEARCH_RESULTS = 10
WIKI_LANGUAGE = 'de'

def get_wiki_page(topic_text):
    user_page = None
    try:
        user_page = wikipedia.page(
            title=topic_text,
            auto_suggest=False,
            redirect=True)

    except wikipedia.exceptions.DisambiguationError:
        return None
    except wikipedia.exceptions.PageError:
        return None
    except wikipedia.exceptions.HTTPTimeoutError:
        return None

    return user_page


def exist_wiki_page(topic_text):
    return get_wiki_page(topic_text) != None


def wiki_menu(wiki_results):
    while True:
        wiki_list = []
        for i, page in enumerate(wiki_results):
            key_value = '[' + str(i+1) + '] ' + page
            wiki_list.append(key_value)
        welcome.info_box(wiki_list, alignment='left')

        idx_str = input(welcome.user_input_nice("Bitte wählen Sie ein Thema aus: "))
        try:
            idx = int(idx_str)
        except ValueError:
            val_err = f'{idx_str} ist nicht in der Liste!'
            welcome.error_box(val_err)
            continue
        if idx >= len(wiki_results) + 1 or idx < 0:
            is_err = f'Diese Auswahl existiert nicht!'
            welcome.error_box(is_err)
            continue
        return idx


def wiki_search(theme_text):
    wikipedia.set_lang(WIKI_LANGUAGE)
    wiki_results = wikipedia.search(
        query=theme_text,
        results=MAX_WIKI_SEARCH_RESULTS,
        suggestion=False)

    for wiki_result in wiki_results:
        if not exist_wiki_page(wiki_result):
            wiki_results.remove(wiki_result)

    if len(wiki_results) > 1:
        idx = wiki_menu(wiki_results)
    else:
        return None

    return  get_wiki_page(wiki_results[idx - 1])


