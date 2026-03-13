# ordlistor.py - Alla ord för spelet

LATTA_ORD = (
    ('HUND',    'Husdjur som skäller'),
    ('KATT',    'Husdjur som jamar'),
    ('BOLL',    'Rund leksak'),
    ('BOK',     'Läser man i'),
    ('SOL',     'Lyser på himlen'),
    ('BIL',     'Fordon med fyra hjul'),
    ('FISK',    'Simmar i vatten'),
    ('TRÄD',    'Växer i skogen'),
    ('HEM',    'Där man bor'),
    ('FÅGEL',   'Flyger i luften'),
)

MEDEL_ORD = (
    ('PYTHON',  'Programmeringsspråk'),
    ('DATOR',   'Elektronisk maskin'),
    ('SKOLA',   'Plats för lärande'),
    ('MUSIK',   'Sång och ljud'),
    ('SPORT',   'Fysisk aktivitet'),
    ('FOTBOLL', 'Spelas med fötterna'),
    ('GITARR',  'Stränginstrument'),
    ('BATTERI', 'Lagrar energi'),
    ('KAMERA',  'Tar bilder'),
    ('ROBOT',   'Automatisk maskin'),
)

SVARA_ORD = (
    ('PROGRAMMERING', 'Att skriva kod'),
    ('ALGORITM',      'Steg-för-steg instruktioner'),
    ('DATABAS',       'Lagrar information'),
    ('FUNKTION',      'Återanvändbar kod'),
    ('VARIABEL',      'Lagrar värden'),
    ('KRYPTERING',    'Gömmer information'),
    ('KOMPILATOR',    'Översätter kod'),
    ('ITERATION',     'Upprepning i kod'),
    ('REKURSION',     'Funktion som anropar sig själv'),
    ('ARVSKLASSER',   'OOP-koncept i programmering'),
)

ALLA_ORD = {
    'lätt':  LATTA_ORD,
    'medel': MEDEL_ORD,
    'svår':  SVARA_ORD
}

GUBBEN_STADIER = [
    # Stadium 0 - tomt
    [
        "  +---+",
        "  |   |",
        "      |",
        "      |",
        "      |",
        "      |",
        "========="
    ],
    # Stadium 1 - huvud
    [
        "  +---+",
        "  |   |",
        "  O   |",
        "      |",
        "      |",
        "      |",
        "========="
    ],
    # Stadium 2 - kropp
    [
        "  +---+",
        "  |   |",
        "  O   |",
        "  |   |",
        "      |",
        "      |",
        "========="
    ],
    # Stadium 3 - vänster arm
    [
        "  +---+",
        "  |   |",
        "  O   |",
        " /|   |",
        "      |",
        "      |",
        "========="
    ],
    # Stadium 4 - höger arm
    [
        "  +---+",
        "  |   |",
        "  O   |",
        " /|\\  |",
        "      |",
        "      |",
        "========="
    ],
    # Stadium 5 - vänster ben
    [
        "  +---+",
        "  |   |",
        "  O   |",
        " /|\\  |",
        " /    |",
        "      |",
        "========="
    ],
    # Stadium 6 - höger ben (GAME OVER)
    [
        "  +---+",
        "  |   |",
        "  O   |",
        " /|\\  |",
        " / \\  |",
        "      |",
        "========="
    ]
]

MAX_LIV = {
    'lätt':  6,
    'medel': 6,
    'svår':  6
}