# funktioner.py - Alla funktioner för spelet

import os
import random
import json
from datetime import datetime
from ordlistor import ALLA_ORD, GUBBEN_STADIER, MAX_LIV


def rensa_skarm():
    os.system('cls' if os.name == 'nt' else 'clear')


def visa_huvudmeny():
    rensa_skarm()
    print("\n" + "=" * 40)
    print("       🎮  HÄNGA GUBBEN  🎮")
    print("=" * 40)
    print("\n  1. 🎯 Spela")
    print("  2. 🏆 Highscore")
    print("  3. 📖 Regler")
    print("  4. ❌ Avsluta")
    print("\n" + "=" * 40)


def visa_regler():
    rensa_skarm()
    print("\n" + "=" * 40)
    print("         📖  REGLER")
    print("=" * 40)
    print("""
🎯 MÅL: Gissa ordet innan gubben hängs!

📝 SÅ HÄR SPELAR DU:
  1. Ett hemligt ord väljs slumpmässigt
  2. Du ser antalet bokstäver: _ _ _ _
  3. Gissa EN bokstav i taget
  4. Rätt → bokstaven visas i ordet
  5. Fel  → gubben ritas lite till
  6. 6 fel = GAME OVER

✅ VINNA:  Gissa alla bokstäver i tid
❌ FÖRLORA: Gubben blir helt ritad

💡 TIPS: Ledtråd finns men kostar 1 liv
⭐ POÄNG: Baseras på antal liv kvar
    """)
    input("Tryck ENTER för att gå tillbaka...")


def fa_svarighetsgrad():
    while True:
        rensa_skarm()
        print("\n" + "=" * 40)
        print("      🎚️  SVÅRIGHETSGRAD")
        print("=" * 40)
        print("\n  1. 🟢 Lätt  (korta enkla ord)")
        print("  2. 🟡 Medel (vanliga ord)")
        print("  3. 🔴 Svår  (långa tekniska ord)")
        print("\n" + "=" * 40)

        try:
            val = int(input("\nDitt val (1-3): "))
            if val == 1:
                return 'lätt'
            elif val == 2:
                return 'medel'
            elif val == 3:
                return 'svår'
            else:
                print("❌ Välj 1, 2 eller 3!")
                input("Tryck ENTER för att försöka igen...")
        except ValueError:
            print("❌ Skriv en siffra!")
            input("Tryck ENTER för att försöka igen...")


def valj_slumpmassigt_ord(svarighetsgrad):
    ordlista = ALLA_ORD[svarighetsgrad]
    ord, ledtrad = random.choice(ordlista)
    return ord, ledtrad


def visa_gubben(antal_fel):
    print()
    for rad in GUBBEN_STADIER[antal_fel]:
        print("  " + rad)
    print()


def visa_dolt_ord(ord, gissade_bokstaver):
    return " ".join(b if b in gissade_bokstaver else "_" for b in ord)


def ar_ordet_klart(ord, gissade_bokstaver):
    return all(b in gissade_bokstaver for b in ord)


def fa_bokstav(gissade_bokstaver):
    while True:
        try:
            bokstav = input("\n💭 Gissa en bokstav: ").strip().upper()

            if len(bokstav) != 1:
                print("❌ Skriv endast EN bokstav!")
                continue
            if not bokstav.isalpha():
                print("❌ Det måste vara en bokstav (A-Ö)!")
                continue
            if bokstav in gissade_bokstaver:
                print(f"⚠️  '{bokstav}' är redan gissad! Försök igen.")
                continue

            return bokstav

        except Exception as e:
            print(f"❌ Något gick fel: {e}")


def berakna_poang(antal_fel, max_liv):
    return max((max_liv - antal_fel) * 100, 0)


def ladda_highscore():
    try:
        with open('highscore.json', 'r', encoding='utf-8') as fil:
            data = json.load(fil)
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def spara_highscore(highscores):
    try:
        with open('highscore.json', 'w', encoding='utf-8') as fil:
            json.dump(highscores, fil, indent=4, ensure_ascii=False)
    except IOError:
        print("❌ Kunde inte spara highscore!")


def lagg_till_highscore(namn, poang, svarighetsgrad):
    highscores = ladda_highscore()
    highscores.append({
        'namn':           namn,
        'poang':          poang,
        'svarighetsgrad': svarighetsgrad,
        'datum':          datetime.now().strftime("%Y-%m-%d %H:%M")
    })
    highscores.sort(key=lambda x: x['poang'], reverse=True)
    spara_highscore(highscores[:10])


def visa_highscore():
    rensa_skarm()
    highscores = ladda_highscore()

    print("\n" + "=" * 40)
    print("       🏆  TOP 10 HIGHSCORES  🏆")
    print("=" * 40)

    if not highscores:
        print("\n  📊 Inga highscores ännu!")
        print("  Bli först att sätta ett rekord! 🚀")
    else:
        print()
        for i, s in enumerate(highscores, 1):
            print(f"  {i:2}. {s['namn']:15} {s['poang']:4}p  "
                  f"({s['svarighetsgrad']:5})  {s['datum']}")

    print("\n" + "=" * 40)
    input("\nTryck ENTER för att gå tillbaka...")