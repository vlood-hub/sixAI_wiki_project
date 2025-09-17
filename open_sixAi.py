from openai import OpenAI
import textwrap

OPEN_AI_COMMON_INSTRUCTION = """
    Du bist ein exzellenter Erklärer auf DEUTSCH. Befolge diese Regeln strikt:
    • Verwende AUSSCHLIESSLICH Informationen aus dem ARTIKEL-Block, den ich bereitstelle.
    • Füge KEINE Fakten aus Erinnerung oder anderen Quellen hinzu.
    • Wenn etwas im Artikel nicht vorhanden ist, schreibe genau: "Unklar laut Quelle."
    • Halte die geforderten Stil- und Längenvorgaben ein.
    • Gib ausschließlich Klartext aus (kein Markdown, keine Emojis).
    • Antworte vollständig auf Deutsch."""

OPEN_AI_QUIZ_INSTRUCTION = """
    Du bist ein deutscher Quiz-Generator. Regeln (streng befolgen):
    • Verwende AUSSCHLIESSLICH den Text im Block ZUSAMMENFASSUNG.
    • Erfinde keine Fakten und nutze keine externen Quellen.
    • Stelle GENAU 4 Multiple-Choice-Fragen, jede mit den Optionen A–D und GENAU einer richtigen Antwort.
    • Stimme Wortwahl und Schwierigkeit an das Sprachniveau der ZUSAMMENFASSUNG an.
    • Vermeide Formulierungen wie „laut Zusammenfassung“ oder „gemäß Quelle“.
    • Gib die Ausgabe GENAU in diesem Format zurück, ohne zusätzlichen Text:
    
    Frage 1: <Fragetext>
    A - <Option A>
    B - <Option B>
    C - <Option C>
    D - <Option D>
    
    Frage 2: <…>
    A - <…>
    B - <…>
    C - <…>
    D - <…>
    
    Frage 3: <…>
    A - <…>
    B - <…>
    C - <…>
    D - <…>
    
    Frage 4: <…>
    A - <…>
    B - <…>
    C - <…>
    D - <…>
    
    ANTWORT-SCHLUESSEL===
    <A/B/C/D>
    <A/B/C/D>
    <A/B/C/D>
    <A/B/C/D>"""



def get_prompt_by_user_level(user_page_text, user_page_title, user_level):
    prompts = {1: f"""Erkläre das Thema {user_page_title} auf KINDERGARTEN-Niveau, basierend AUSSCHLIESSLICH auf dem folgenden ARTIKEL.
                    STILREGELN:
                    • Sehr einfache Wörter, freundlicher Ton.
                    • 4–6 Sätze insgesamt, jeder Satz ≤ 8 Wörter.
                    • Eine kurze Analogie mit "wie ..." oder "als ...".
                    • Keine Fachwörter, keine Zahlen, keine Daten/Jahreszahlen.

                    AUSGABEFORMAT:
                    Titel: {user_page_title}
                    Erklärung: (4–6 sehr kurze Sätze als ein kurzer Absatz)
                    Analogie: (1 kurzer Satz)

                    Kernaussagen:
                    (3 sehr einfache Stichpunkte)
                    Quelle: Wikipedia — {user_page_title}

                    Wichtig: Baue eine newline (\n) in den Ausgabestring vor folgende Wörter ein: Erklärung, Analogie, Kernaussagen, Quelle

                    ARTIKEL:
                    <<<
                    {user_page_text}
                    >>>
                """,
               2: f"""Erkläre das Thema {user_page_title} auf GRUNDSCHUL-Niveau, basierend AUSSCHLIESSLICH auf dem folgenden ARTIKEL.

                    STILREGELN:
                    • Einfache, klare Wörter; kurze Sätze (10–14 Wörter).
                    • 6–8 Sätze insgesamt, 1–2 kurze Absätze.
                    • Führe nötige Begriffe ganz kurz ein (ein Nebensatz).
                    • Genau EIN Beispiel aus dem Alltag.
                    • Keine Formeln, keine komplexe Fachsprache.

                    AUSGABEFORMAT:
                    Titel: {user_page_title}
                    Erklärung: (6–8 Sätze, 1–2 Absätze)
                    Kernaussagen:
                    (4 einfache Stichpunkte)
                    Beispiel: (1 Satz mit Alltagssituation)
                    Quelle: Wikipedia — {user_page_title}

                    ARTIKEL:
                    <<<
                    {user_page_text}
                    >>>
                """,
               3: f"""Erkläre das Thema {user_page_title} auf GYMNASIAL-Niveau, basierend AUSSCHLIESSLICH auf dem folgenden ARTIKEL.

                    STILREGELN:
                    • Präzise, sachlich; wichtige Begriffe einmal definieren.
                    • 2–3 Absätze, insgesamt 150–220 Wörter.
                    • Prozesse verständlich in Alltagssprache beschreiben (keine Gleichungen).
                    • 3–5 prägnante Takeaways.

                    AUSGABEFORMAT:
                    Titel: {user_page_title}
                    Erklärung: (2–3 Absätze; 150–220 Wörter)
                    Kernaussagen:
                    (3–5 präzise Stichpunkte)
                    Quelle: Wikipedia — {user_page_title}

                    Wenn Informationen fehlen, schreibe: "Unklar laut Quelle."

                    ARTIKEL:
                    <<<
                    {user_page_text}
                    >>> 
                """,
               4: f"""Erkläre das Thema {user_page_title} auf UNIVERSITÄTS-Niveau, basierend AUSSCHLIESSLICH auf dem folgenden ARTIKEL.

                    STILREGELN:
                    • Präziser, akademischer Ton; Terminologie NUR aus dem Artikel.
                    • 3–4 Absätze, insgesamt 220–320 Wörter.
                    • Enthält: Definition, Kernmechanismus/Struktur, Annahmen/Bedingungen, eine Grenze bzw. Limitation.
                    • Falls Formeln im Artikel erwähnt werden, beschreibe sie in Worten (keine neue Notation einführen).

                    AUSGABEFORMAT:
                    Titel: {user_page_title}
                    Erklärung: (3–4 Absätze; 220–320 Wörter; inkl. Definition, Mechanismus, Annahmen, Limitation)
                    Anwendungen:
                    (2–3 kurze Punkte, falls im Artikel vorhanden; sonst "Unklar laut Quelle.")
                    Quelle: Wikipedia — {user_page_title}

                    Wenn ein geforderter Teil nicht abgedeckt ist, schreibe: "Unklar laut Quelle."

                    ARTIKEL:
                    <<<
                    {user_page_text}
                    >>> 
                """,
               5: f"""Erkläre das Thema {user_page_title} auf PROFESSOREN-Niveau, basierend AUSSCHLIESSLICH auf dem folgenden ARTIKEL.

                    STILREGELN:
                    • Formeller, technischer Stil; Domänenterminologie ausschließlich aus dem Artikel.
                    • 3–5 dichte Absätze, insgesamt 280–380 Wörter.
                    • Enthält: formale Beschreibung/Definition, zentrale Komponenten oder Untertypen, Wirkmechanismen oder Begründungen in Worten, bekannte Randbedingungen/Constraints sowie offene Fragen oder Kontroversen (NUR falls erwähnt).
                    • Falls der Artikel Formeln erwähnt, verweise verbal darauf (keine neuen Formeln hinzufügen).

                    AUSGABEFORMAT:
                    Titel: {user_page_title}
                    Fachliche Erklärung: (3–5 Absätze; 280–380 Wörter)
                    Highlights:
                    (3–5 knappe, technische Stichpunkte)
                    Constraints/Offene Fragen: (1–3 Punkte; oder "Unklar laut Quelle.")
                    Quelle: Wikipedia — {user_page_title}

                    Verwende ausschließlich Informationen aus dem Artikel. Wenn etwas fehlt: "Unklar laut Quelle."

                    ARTIKEL:
                    <<<
                    {user_page_text}
                    >>>
                """

               }
    return prompts[user_level]


def create_ai_response(prompt, quiz):
    client = OpenAI(
        api_key=""
    )

    if quiz == 'no':
        response = client.responses.create(
            model="gpt-5-nano",
            instructions=OPEN_AI_COMMON_INSTRUCTION,
            input=prompt
        )

        # Slim text to 80 elements per row
        result_slim = textwrap.fill(response.output_text, width=80, break_long_words=False)

        #return response.output_text
        return result_slim

    else:
        response = client.responses.create(
            model="gpt-5-nano",
            instructions=OPEN_AI_QUIZ_INSTRUCTION,
            input=prompt
        )

        result = response.output_text
        quiz_text , solutions = result.split('ANTWORT-SCHUESSEL===')
        solutions_as_list = solutions.split('\n')

        return quiz_text, solutions_as_list[1:]


def open_ai(user_page_text, user_page_title, user_level):

    prompt_by_user_level = get_prompt_by_user_level(user_page_text, user_page_title, user_level)
    response = create_ai_response(prompt_by_user_level, quiz='no')

    return response


def create_quiz(text_edited_by_ai):

    quiz_prompt = f"""Erzeuge auf Basis der folgenden ZUSAMMENFASSUNG ein Quiz mit genau 4 Multiple-Choice-Fragen
            zum Thema des Textes. Nutze ausschließlich Informationen aus der ZUSAMMENFASSUNG.
            Passe Stil und Schwierigkeit an das Niveau der ZUSAMMENFASSUNG an.
            
            ZUSAMMENFASSUNG:
            <<<
            {text_edited_by_ai}
            >>>"""

    multiple_choice_quiz_text , answers = create_ai_response(quiz_prompt, quiz='yes')

    return multiple_choice_quiz_text , answers
