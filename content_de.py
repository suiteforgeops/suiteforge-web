"""German texts. One page only: /de/jezko/ (AM-11 in Jezko/docs/ameliorations.md).

Same shape as FR_APPS in content_fr.py. DE_STRINGS translates the template strings the page uses, keyed by their
English text: build.py stops with the missing key when a template changes. "du" and the glossary: Jezko/docs/allemand.md.
The page describes the version that ships in German: 70 grammar cards, Serbian only until Croatian is in the app.
"""

DE_APPS = {
    "jezko": {
        "category_label": "Bildung",
        "tagline": "Serbisch für die ganze Familie, 10 Minuten am Tag.",
        "hero_sub": "Dein Kind versteht Baka und Deka, traut sich aber nicht zu antworten? Du hast in eine serbische Familie geheiratet oder die Sprache als Kind nie richtig gelernt? Mit Ježko wird Serbisch zum täglichen Ritual: eine Geschichte, ein Igel, zehn Minuten. Begleite Milena, sprich ab der ersten Lektion und lerne, beide Alphabete zu lesen.",
        "seo_title": "Ježko: Serbisch lernen für Kinder und Erwachsene",
        "seo_desc": "Mit Ježko lernen Kinder und Erwachsene Serbisch in einer Geschichte mit 300 Lektionen, A1 bis B2: sprechen, Latein und Kyrillisch lesen, 10 Min. am Tag.",
        "price_note": "Die ersten 7 Lektionen kostenlos · Deutsch, Englisch, Französisch",
        "languages": ["de", "en", "fr"],
        "highlights": [
            ("300 Lektionen", "Eine Geschichte von A1 bis B2, neue Staffeln in Arbeit"),
            ("10 Min.", "Am Tag: eine kurze, vollständige Einheit"),
            ("2 Alphabete", "Erst die lateinische Schrift, dann die kyrillische"),
            ("5 Profile", "Kinder und Erwachsene, mit oder ohne Vorkenntnisse"),
        ],
        "features": [
            ("Eine echte Geschichte, 300 Lektionen", "Milena ist 10, halb Französin, halb Serbin. Den Sommer verbringt sie bei ihren Großeltern in Serbien, zusammen mit Ježko, einem Igel aus dem Garten, der in ihrem Rucksack aufgewacht ist. Von A1 bis B2 lernst du die Wörter, die du wirklich brauchst: der Markt, die Slava, das Dorf, dann ein Sommer in Belgrad und die Familiengeschichten am Feuer."),
            ("Sprechen ab dem ersten Tag", "Zuhören, jeden Satz nachsprechen, sich aufnehmen und mit dem Vorbild vergleichen, ganz ohne Bewertung. Im Challenge-Modus gibt es Sterne für jedes erkannte Wort, direkt auf dem iPhone. Und ein Stimmtagebuch, das du Oma schicken kannst."),
            ("Milena spielen", "Spiel die Szene nach: Die Familie gibt dir das Stichwort, du antwortest mit Milenas Sätzen. Ab Lektion 50 heißt es „Sad ti!“ (jetzt du): Du sagst Sätze aus früheren Lektionen auswendig auf Serbisch."),
            ("Beide Alphabete lesen", "Erst die lateinische Schrift, dann die kyrillische, eine Buchstabengruppe nach der anderen. Die Lektionen wechseln nach und nach ins Kyrillische, so wie du die Buchstaben lernst. Das Lesen wächst mit der Geschichte."),
            ("Grammatik, ohne Regeln zu pauken", "Zuerst kommen die Wörter. Danach erklären 70 kurze Karten, warum man „volim čokoladu“ sagt, jede mit einem Mini-Quiz. Und in Spielen kommen die Wörter zum Einsatz: Paare finden, Lücken füllen, Sätze ordnen."),
            ("Für die ganze Familie", "Bis zu 5 Profile, auf iPhone und iPad, für Kinder, die lesen können, und für Erwachsene, ob sie Serbisch schon verstehen oder bei null anfangen. Jüngere Kinder können zuhören und nachsprechen, wenn jemand dabei ist, der ihnen sagt, was es bedeutet. Jedes Wort kommt zum richtigen Zeitpunkt wieder, und eine Übersicht zeigt den Fortschritt, die laut gesprochenen Sätze und die Woche."),
        ],
        "steps": [
            ("Leg die Profile der Familie an", "Bis zu fünf Lernende, Kinder und Erwachsene, alle auf ihrem eigenen Weg und in ihrem Tempo."),
            ("Zehn Minuten am Tag", "Zum Aufwärmen die Wörter, die dran sind, dann eine neue Szene der Geschichte, deine Sätze laut gesprochen und ein Spiel."),
            ("Hör den Fortschritt", "Die Wörter kommen zum richtigen Zeitpunkt wieder. Die Übersicht zeigt, was diese Woche gelernt und laut gesprochen wurde."),
        ],
        "faq": [
            ("Ist Ježko kostenlos?", "Die ersten 7 Lektionen sind kostenlos, mit dem lateinischen Alphabet und der ersten Gruppe kyrillischer Buchstaben, für ein Profil. Ježko Familie schaltet alle 300 Lektionen und bis zu 5 Profile frei: als Monatsabo, als Jahresabo mit 7 Tagen kostenloser Testphase oder als einmaligen Kauf für immer. Alle drei lassen sich über die Familienfreigabe teilen. Wenn du schon etwas Serbisch sprichst, findet der Einstufungstest deinen Startpunkt, und die 7 kostenlosen Lektionen beginnen dort."),
            ("Mit welcher App kann mein Kind Serbisch lernen?", "Ježko ist eine App für iPhone und iPad für Kinder, die lesen können, und ihre Eltern, vor allem für Familien der serbischen Diaspora. Jüngere Kinder können die Sätze anhören und nachsprechen, wenn jemand dabei ist. Statt einzelner Wörter erzählt sie eine einzige Geschichte in 300 Lektionen (A1 bis B2), lässt Kinder ab der ersten Lektion laut sprechen und bringt ihnen das lateinische und das kyrillische Alphabet bei. Ohne Werbung, ohne Konto, ohne Tracking."),
            ("Lernt man mit Ježko auch Kyrillisch?", "Ja. Ježko beginnt mit dem lateinischen Alphabet und führt dann das kyrillische ein, eine Buchstabengruppe nach der anderen. Die Lektionen wechseln nach und nach ins Kyrillische, sobald die Buchstaben bekannt sind. Du kannst die Anzeige auch selbst wählen: lateinisch, gemischt oder kyrillisch."),
            ("Können auch Erwachsene mit Ježko Serbisch lernen?", "Ja. Ježko ist für Erwachsene genauso gemacht wie für Kinder: für alle, deren Partnerin oder Partner aus Serbien kommt, für Erwachsene aus der Diaspora, die die Sprache nie richtig gelernt haben, und für alle, die ganz neu anfangen. Jedes Familienmitglied hat sein eigenes Profil und lernt in seinem Tempo, und die 300 Lektionen reichen von A1 bis B2."),
            ("Ist Ježko für Kinder geeignet?", "Ježko hat keine Werbung, kein Konto, keinen Chat und kein Tracking. Namen, Aufnahmen und Fortschritt bleiben auf euren Geräten und in eurer privaten iCloud, nie bei SuiteForge. In einem Kinderprofil sind Käufe und das Teilen außerhalb der App durch eine Kindersicherung geschützt."),
            ("Funktioniert Ježko offline?", "Ja. Die Lektionen und ihr Ton sind in der App enthalten, Ježko funktioniert also ohne Verbindung. Eine Verbindung braucht es nur, um Ježko Familie zu kaufen oder wiederherzustellen."),
            ("Kann man auf Duolingo Serbisch lernen?", "Nein. Im Dezember 2026 gibt es im Kursangebot von Duolingo kein Serbisch. Serbisch gibt es zum Beispiel bei Drops und Ling, die viele Sprachen anbieten und laut ihren Seiten im App Store Daten verwenden, um dich zu verfolgen, und bei Ježko: nur Serbisch, für Kinder und Erwachsene, in einer Geschichte mit 300 Lektionen, ohne Werbung und ohne Datenerfassung."),
            ("In welchen Sprachen gibt es Ježko?", "Mit Ježko lernst du Serbisch. Die App und alle Übersetzungen gibt es auf Deutsch, Englisch und Französisch."),
        ],
        "permissions": [
            ("Mikrofon (freiwillig)", "Nur wenn du auf die Mikrofontaste tippst: um einen Satz aufzunehmen und mit dem Vorbild zu vergleichen oder um im Challenge-Modus einen Satz zu sagen. Die Aufnahmen bleiben auf deinem Gerät und werden nie an SuiteForge gesendet; nur die, die du als Andenken behältst, liegen auch in deiner privaten iCloud. Du kannst ablehnen und die App trotzdem nutzen: Jeder Sprechteil lässt sich überspringen."),
            ("Spracherkennung (freiwillig)", "Im Challenge-Modus erkennt Ježko die gesprochenen Wörter und vergibt Sterne dafür. Das geschieht vollständig auf deinem iPhone, mit der Spracherkennung von Apple auf dem Gerät. Deine Stimme und die erkannten Wörter werden nie an SuiteForge, an Apple oder an Dritte gesendet, und Ježko nutzt keinen KI-Dienst von Drittanbietern."),
            ("Mitteilungen (freiwillig)", "Eine tägliche Erinnerung an die Lektion, wenn du sie einschaltest. Sie wird lokal auf deinem iPhone geplant."),
        ],
        "hero_shot_alt": "Der Bildschirm „Heute“ in Ježko: ein „Zdravo!“ vom Igel, Lektion 24 ist bereit, und eine Serie von 12 Tagen",
        "shots": [
            "Lektion 23 in Ježko, Hajde napolje!: der illustrierte Dialog zwischen Vuk und Tomi, auf Serbisch mit Übersetzung",
            "Nachsprechen in Ježko: den Satz wie Milena sagen und die eigene Stimme mit dem Vorbild vergleichen",
            "Milena spielen in Ježko: Du sagst Milenas Satz laut",
            "Die Alphabete in Ježko: kyrillische Buchstaben, Gruppe für Gruppe gelernt",
            "Die Reise in Ježko: abgeschlossene Lektionen und der nächste Halt, Lektion 24",
            "Das Paarspiel in Ježko: jedes serbische Wort mit seiner Bedeutung verbinden",
            "Eine Grammatikkarte in Ježko über männliche, weibliche und sächliche Wörter",
            "Die Profile in Ježko: „Wer lernt heute?“ mit vier Profilen der Familie",
            "Karteikarten in Ježko: die Bedeutung sehen und das Wort laut auf Serbisch sagen",
        ],
        "compare": {
            "rows": [
                ("Serbischkurs", ["Ja: 300 Lektionen, A1 bis B2", "Nein", "Ja", "Ja"]),
                ("Daten, mit denen du über Apps und Websites anderer Firmen hinweg verfolgt wirst", ["Keine", "Käufe, Standort, Kontaktinformationen, Inhalte, Kennungen, Nutzung, Diagnose, andere Daten", "Kontaktinformationen, Kennungen, Nutzung", "Käufe, Kontaktinformationen, Kennungen, Nutzung, Diagnose"]),
                ("Mit deiner Identität verknüpfte Daten", ["Keine", "Käufe, Standort, Kontakte, Kontaktinformationen, Finanzinformationen, Inhalte, Suchverlauf, Kennungen, Nutzung, Diagnose, andere Daten", "Kontaktinformationen, Kennungen, Nutzung, Diagnose, andere Daten", "Käufe, Kennungen, Nutzung, Diagnose"]),
                ("Weitere Sprachen", ["Nein, nur Serbisch", "Ja, über 40", "Ja", "Ja"]),
            ],
            "summary": "Duolingo bietet keinen Serbischkurs an. Drops und Ling haben einen, neben vielen anderen Sprachen, doch laut ihren Datenschutzangaben im App Store verwenden beide Daten, um dich über Apps und Websites anderer Firmen hinweg zu verfolgen, und verknüpfen Daten mit deiner Identität, genau wie Duolingo. Mit Ježko lernst du nur Serbisch, in einer Geschichte mit 300 Lektionen für Kinder und Erwachsene, ohne Werbung, ohne Konto und ohne Datenerfassung.",
            "source": "Kurse von Duolingo: öffentliches Kursangebot von Duolingo.",
            "note": "Die großen Apps bringen allen Dutzende Sprachen bei. Ježko bringt Kindern und Erwachsenen eine bei, Serbisch, und zwar mit einer Geschichte.",
        },
    },
}

DE_CATEGORIES = {
    "keepcontact": "Produktivität",
    "crescendo": "Gesundheit und Fitness",
    "fastclear": "Gesundheit und Wohlbefinden",
    "routineflow": "Gesundheit und Wohlbefinden",
    "walkquest": "Gesundheit und Wohlbefinden",
    "noctis": "Gesundheit und Fitness",
}

DE_STRINGS = {
    # head, header, footer
    "Skip to content": "Zum Inhalt springen",
    "Main": "Hauptnavigation",
    "Why": "Warum",
    "Privacy": "Datenschutz",
    "Get": "Laden",
    "{name} app icon": "App-Symbol von {name}",
    "Get Ježko": "Ježko laden",
    "Privacy Policy": "Datenschutzerklärung (Englisch)",
    "Terms of Use": "Nutzungsbedingungen (Englisch)",
    "Support": "Hilfe",
    "Legal notice": "Impressum (Englisch)",
    "Privacy-first iPhone apps for a calmer life. An independent studio, one focused tool at a time.": "iPhone-Apps, die deine Privatsphäre achten, für ein ruhigeres Leben. Ein unabhängiges Studio, ein Werkzeug nach dem anderen.",
    "All rights reserved.": "Alle Rechte vorbehalten.",
    "Made in France · No accounts · No tracking": "Gemacht in Frankreich · Ohne Konto · Ohne Tracking",
    # App Store
    "Download Ježko on the App Store": "Ježko im App Store laden",
    "Download on the": "Laden im",
    "Start with Ježko today.": "Fang heute mit Ježko an.",
    "Free to download. No account. Your data stays yours.": "Kostenlos laden. Kein Konto. Deine Daten bleiben deine.",
    "No account": "Kein Konto",
    "No tracking": "Kein Tracking",
    "Data stays on your iPhone": "Daten bleiben auf deinem iPhone",
    # sections
    "See it in action": "So sieht es aus",
    "Real screens from Ježko.": "Echte Bilder aus Ježko.",
    "Previous screenshots": "Vorherige Bilder",
    "Next screenshots": "Nächste Bilder",
    "Ježko screenshots": "Bilder aus Ježko",
    "What it does": "Was die App kann",
    "Everything you need, nothing you don't.": "Alles, was du brauchst, und nichts darüber hinaus.",
    "How it works": "So funktioniert es",
    "Three steps, then it's a habit.": "Drei Schritte, dann ist es Gewohnheit.",
    "Questions": "Fragen",
    "Frequently asked": "Häufige Fragen",
    "More from SuiteForge": "Mehr von SuiteForge",
    "Same principles, other corners of life.": "Dieselben Grundsätze, andere Bereiche des Lebens.",
    # why
    "Why I made Ježko": "Warum ich Ježko gemacht habe",
    "who makes SuiteForge": "von SuiteForge",
    "Why I make these apps": "Warum ich diese Apps mache (Englisch)",
    "My daughter is 10. She understands Serbian when her grandparents speak, but she doesn't dare answer. I didn't find an app made for her, so I made Ježko: one story, one hedgehog, ten minutes a day.": "Meine Tochter ist 10. Sie versteht Serbisch, wenn ihre Großeltern sprechen, aber sie traut sich nicht zu antworten. Ich habe keine App gefunden, die für sie gemacht ist, also habe ich Ježko gemacht: eine Geschichte, ein Igel, zehn Minuten am Tag.",
    # comparison
    "How it compares": "Im Vergleich",
    " and ": " und ",
    "Comparison of Ježko with Duolingo, Drops und Ling": "Ježko im Vergleich mit Duolingo, Drops und Ling",
    "In short.": "Kurz gesagt.",
    "Source: each app's page on the US App Store, checked on {date}.": "Quelle: die Seite jeder App im US-amerikanischen App Store, geprüft am {date}.",
    "Privacy details are declared by each developer and are not verified by Apple; prices vary by country and change over time. {names} are trademarks of their respective owners; SuiteForge is not affiliated with them.": "Die Datenschutzangaben stammen von den jeweiligen Entwicklern und werden von Apple nicht überprüft; Preise unterscheiden sich je nach Land und ändern sich. {names} sind Marken ihrer jeweiligen Inhaber; SuiteForge steht in keiner Verbindung zu ihnen.",
    # privacy
    "Ježko keeps your data on your device.": "Bei Ježko bleiben deine Daten auf deinem Gerät.",
    "No SuiteForge account. No analytics. No advertising trackers. Here is exactly what Ježko can access, and why.": "Kein SuiteForge-Konto. Keine Analysewerkzeuge. Keine Werbetracker. Hier steht genau, worauf Ježko zugreifen kann und warum.",
    "No ads, no analytics, no trackers": "Keine Werbung, keine Analyse, keine Tracker",
    "Every permission is optional": "Jede Berechtigung ist freiwillig",
    "Nothing stored on our servers": "Nichts liegt auf unseren Servern",
    "Full details in the": "Alle Einzelheiten stehen in der",
    "Ježko Privacy Policy": "Datenschutzerklärung von Ježko (Englisch)",
    # structured data
    "Independent studio making privacy-first iPhone apps for health, wellness, productivity and education. No accounts, no tracking, data stored on-device.": "Unabhängiges Studio für iPhone-Apps, die die Privatsphäre achten: Gesundheit, Wohlbefinden, Produktivität und Bildung. Ohne Konto, ohne Tracking, Daten auf dem Gerät.",
    "USD": "EUR",
    "Beginner to upper intermediate (CEFR A1 to B2)": "Anfang bis gute Mittelstufe (GER A1 bis B2)",
    "Serbian language, Latin and Cyrillic alphabets": "Serbische Sprache, lateinisches und kyrillisches Alphabet",
}
