# main.py - Huvudprogram för Hänga Gubben

from funktioner import *
from ordlistor import MAX_LIV


def starta_spel():
    rensa_skarm()

    svarighetsgrad = fa_svarighetsgrad()
    max_liv        = MAX_LIV[svarighetsgrad]
    ord, ledtrad   = valj_slumpmassigt_ord(svarighetsgrad)

    gissade_bokstaver = []
    antal_fel         = 0
    tips_anvand       = False

    while antal_fel < max_liv:
        rensa_skarm()
        visa_gubben(antal_fel)

        dolt_ord = visa_dolt_ord(ord, gissade_bokstaver)
        print(f"  📝 Ord:      {dolt_ord}")
        print(f"  ❤️  Liv kvar: {max_liv - antal_fel}")
        print(f"  🔤 Gissade:  "
              f"{', '.join(sorted(gissade_bokstaver)) if gissade_bokstaver else 'Inga än'}")

        if ar_ordet_klart(ord, gissade_bokstaver):
            rensa_skarm()
            print("\n" + "=" * 40)
            print("      🎉  GRATTIS! DU VANN!  🎉")
            print("=" * 40)
            print(f"\n  ✅ Ordet var:  {ord}")
            print(f"  💡 Ledtråd:    {ledtrad}")
            print(f"  ❤️  Liv kvar:   {max_liv - antal_fel}")
            poang = berakna_poang(antal_fel, max_liv)
            print(f"  ⭐ Poäng:      {poang}")

            namn = input("\n👤 Ditt namn för highscore: ").strip()
            if namn:
                lagg_till_highscore(namn, poang, svarighetsgrad)
                print("  ✅ Highscore sparad!")

            input("\nTryck ENTER för att fortsätta...")
            return

        print("\n" + "-" * 40)
        print("  1. 🔤 Gissa en bokstav")
        if not tips_anvand:
            print("  2. 💡 Använd tips (kostar 1 liv)")
        print("  3. Ge upp")
        print("-" * 40)

        try:
            val = int(input("\nDitt val: "))

            if val == 1:
                bokstav = fa_bokstav(gissade_bokstaver)
                gissade_bokstaver.append(bokstav)

                if bokstav in ord:
                    print(f"\n  ✅ Rätt! '{bokstav}' finns i ordet!")
                else:
                    antal_fel += 1
                    print(f"\n  ❌ Fel! '{bokstav}' finns INTE i ordet!")

                input("  Tryck ENTER för att fortsätta...")

            elif val == 2 and not tips_anvand:
                print(f"\n  💡 Ledtråd: {ledtrad}")
                antal_fel  += 1
                tips_anvand = True
                input("  Tryck ENTER för att fortsätta...")

            elif val == 3:
                print(f"\n  😢 Du gav upp! Ordet var: {ord}")
                input("  Tryck ENTER för att fortsätta...")
                return

            else:
                print("  ❌ Ogiltigt val!")
                input("  Tryck ENTER för att försöka igen...")

        except ValueError:
            print("  ❌ Skriv en siffra!")
            input("  Tryck ENTER för att försöka igen...")

    # GAME OVER
    rensa_skarm()
    visa_gubben(antal_fel)
    print("\n" + "=" * 40)
    print("         💀  GAME OVER!  💀")
    print("=" * 40)
    print(f"\n  😢 Ordet var: {ord}")
    print(f"  💡 Ledtråd:   {ledtrad}")
    input("\nTryck ENTER för att fortsätta...")


def main():
    while True:
        visa_huvudmeny()

        try:
            val = int(input("\nDitt val (1-4): "))

            if val == 1:
                starta_spel()
            elif val == 2:
                visa_highscore()
            elif val == 3:
                visa_regler()
            elif val == 4:
                rensa_skarm()
                print("\n  👋 Tack för att du spelade! Hejdå!\n")
                break
            else:
                print("  ❌ Välj 1-4!")
                input("  Tryck ENTER för att fortsätta...")

        except ValueError:
            print("  ❌ Skriv en siffra!")
            input("  Tryck ENTER för att fortsätta...")
        except KeyboardInterrupt:
            print("\n\n  👋 Programmet avslutades!")
            break


if __name__ == "__main__":
    main()