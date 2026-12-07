import streamlit as st

st.set_page_config(page_title="Flucht vor Prof. Drone", page_icon="cover.jpeg")

# Spielstand & Inventar im Gedächtnis der App speichern
if "schritt" not in st.session_state:
    st.session_state.schritt = "start"
if "inventar" not in st.session_state:
    st.session_state.inventar = []
if "zustand" not in st.session_state:
    st.session_state.zustand = []
if "name" not in st.session_state:
    st.session_state.name = ""
if "q1" not in st.session_state:
    st.session_state.q1 = ""
if "q21" not in st.session_state:
    st.session_state.q21 = ""

# Titel der App
st.title("🔦 Flucht vor Prof. Drone")

# Status-Leiste oben anzeigen, sobald man etwas hat
if st.session_state.inventar or st.session_state.zustand:
    col1, col2 = st.columns(2)
    with col1:
        if st.session_state.inventar:
            st.info("🎒 **Tasche:** " + ", ".join(st.session_state.inventar))
    with col2:
        if st.session_state.zustand:
            st.warning("❤️ **Zustand:** " + ", ".join(st.session_state.zustand))

st.divider()

# ==========================================
# TAG 1
# ==========================================

if st.session_state.schritt == "start":
    st.image("cover.jpeg", use_container_width=True)
    st.subheader("Bist du bereit?")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ Ja", use_container_width=True):
            st.session_state.schritt = "intro"
            st.rerun()
    with col2:
        if st.button("❌ Nein", use_container_width=True):
            st.session_state.schritt = "sicher"
            st.rerun()

elif st.session_state.schritt == "sicher":
    st.subheader("Bist du dir sicher?")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Doch, ich bin bereit!", use_container_width=True):
            st.session_state.schritt = "intro"
            st.rerun()
    with col2:
        if st.button("Ja, ich bin mir sicher!", use_container_width=True):
            st.session_state.schritt = "egal_start"
            st.rerun()

elif st.session_state.schritt == "egal_start":
    st.write("*Egal, lass uns starten!*")
    if st.button("Weiter ➡️"):
        st.session_state.schritt = "intro"
        st.rerun()

elif st.session_state.schritt == "intro":
    st.write("⏳ *loading...*")
    st.write(
        "Du wachst in einem fremden Raum auf, es ist dunkel. Als du dich umschaust, "
        "siehst du ein kleines, enges Fenster, wodurch nur ein einziger Lichtstrahl leuchtet. "
        "Vor dem Fenster ist ein enges Gitter. *'Da passt kein Mensch durch'*, denkst du dir. "
        "Nachdem du eine Weile nachdenkst, erschließt du dir, dass dies wahrscheinlich ein Keller ist. "
        "Nicht deiner."
    )
    st.write(
        "Rechts neben dir findest du eine Tasche. In der Tasche findest du einen Brief:"
    )
    st.info(
        "✉️ *'Willkommen in meinem Labor. Du und deine Freunde werdet mein nächstes Testobjekt sein. "
        "Ich habe bei allen meinen Versuchskaninchen jedoch eine Regel. Ihr habt 7 Tage zu entkommen. "
        "Lasst euch nicht erwischen, liebe Grüße, Prof. Drone.'*"
    )
    st.write("Du hebst die Tasche auf.")
    st.divider()
    st.write("**Du schaust dich um. Was möchtest du tun?**")

    if st.button("🪟 (A) Versuchen aus dem Fenster zu klettern", use_container_width=True):
        st.session_state.q1 = "A"
        st.session_state.zustand.append("Wunde")
        st.session_state.schritt = "wahl_a"
        st.rerun()

    if st.button("🔍 (B) Den Raum erkunden", use_container_width=True):
        st.session_state.q1 = "B"
        st.session_state.inventar.append("Taschenlampe")
        st.session_state.schritt = "wahl_b"
        st.rerun()

elif st.session_state.schritt == "wahl_a":
    st.write(
        "Du reißt an dem Gitter, jedoch ohne Erfolg. Es bewegt sich nichts. "
        "Als du probierst, stärker zu ziehen, rutscht du ab und verletzt dich."
    )
    st.error("🩸 **Du hast jetzt eine Wunde**")
    if st.button("Weiter ➡️"):
        st.session_state.schritt = "name_fragen"
        st.rerun()

elif st.session_state.schritt == "wahl_b":
    st.write(
        "Du schaust dich um und tastest an einer Wand entlang. Du stößt gegen einen Schrank, "
        "wodurch eine Box runterfällt. Als du die Box öffnest, findest du eine Taschenlampe. "
        "Du hebst sie auf und tust sie in die Tasche."
    )
    st.success("🔦 **Du hast jetzt eine Taschenlampe**")
    if st.button("Weiter ➡️"):
        st.session_state.schritt = "name_fragen"
        st.rerun()

elif st.session_state.schritt == "name_fragen":
    st.write("Du überlegst, was dein Name ist...")
    eingabe = st.text_input("Was ist dein Name?")
    if st.button("Namen bestätigen"):
        if eingabe.strip() != "":
            st.session_state.name = eingabe
            st.session_state.schritt = "tag1_ende"
            st.rerun()
        else:
            st.warning("Bitte gib zuerst einen Namen ein!")

elif st.session_state.schritt == "tag1_ende":
    st.write(f"Genau! Mein Name war **{st.session_state.name}**.")
    st.write("Es wird langsam dunkel, also entscheidest du dich ins Bett zu gehen.")
    st.divider()
    st.subheader("🌙 ~ TAG 1 IST VORBEI ~")

    if st.button("☀️ Weiter zu Tag 2 ➡️", use_container_width=True):
        st.session_state.schritt = "tag2_start"
        st.rerun()

# ==========================================
# TAG 2
# ==========================================

elif st.session_state.schritt == "tag2_start":
    st.subheader("☀️ ~ TAG 2 BEGINNT ~")
    st.write(
        "Leichte Sonnenstrahlen leuchten durch das Gitter. Man kann den Staub regelrecht durch das kleine Zimmer schweben sehen. "
        "Du wachst auf. Deine Augen müssen sich nicht mal an das Licht gewöhnen, da es so dunkel ist. "
        "Du streckst dich und schaust dich ein letztes Mal um."
    )
    st.divider()

    # Pfad A: Man hat die Wunde aus Tag 1
    if st.session_state.q1 == "A":
        st.write("Deine Wunde sieht schon besser aus und ist halbwegs verheilt.")
        st.write("**Was hast du heute vor?**")
        if st.button("🔍 (C) Das Zimmer erkunden", use_container_width=True):
            st.session_state.q21 = "C"
            if "Taschenlampe" not in st.session_state.inventar:
                st.session_state.inventar.append("Taschenlampe")
            st.session_state.schritt = "tag2_wunde_c"
            st.rerun()
        if st.button("🛏️ (D) Dich von deiner Verletzung erholen", use_container_width=True):
            st.session_state.q21 = "D"
            st.session_state.schritt = "tag2_wunde_d"
            st.rerun()

    # Pfad B: Man hat keine Wunde (und bereits die Taschenlampe)
    elif st.session_state.q1 == "B":
        st.write("Du suchst den Raum mit der Taschenlampe genauer ab und findest eine Tür.")
        st.write("**Was möchtest du tun?**")
        if st.button("🚪 (A) Versuchen, die Tür zu öffnen", use_container_width=True):
            st.session_state.schritt = "tag2_gesund_a"
            st.rerun()
        if st.button("🔎 (B) Die Tür untersuchen", use_container_width=True):
            st.session_state.schritt = "tag2_gesund_b"
            st.rerun()

elif st.session_state.schritt == "tag2_wunde_c":
    st.write(
        "Du schaust dich um und tastest an einer Wand entlang. Du stößt gegen einen Schrank, "
        "wodurch eine Box runterfällt. Als du die Box öffnest, findest du eine Taschenlampe. Du hebst sie auf."
    )
    st.success("🔦 **Du hast jetzt eine Taschenlampe**")
    st.write(
        "Du suchst den Raum mit der Taschenlampe genauer ab und findest eine Tür. "
        "Als du die Tür untersuchst, findest du ein kleines Schloss."
    )
    st.write(
        "Du untersuchst weiterhin das Zimmer, mit der Hoffnung einen Schlüssel zu finden, jedoch ohne Erfolg. "
        "Die Zeit vergeht schneller als du denkst, bevor es schon wieder Abend ist."
    )
    if st.button("Weiter ➡️"):
        st.session_state.schritt = "tag2_ende"
        st.rerun()

elif st.session_state.schritt == "tag2_wunde_d":
    st.write(
        "Du hast dich entschieden, heute doch noch lieber im Bett zu bleiben und dich auszuruhen. "
        "Du legst dich sofort wieder hin."
    )
    if st.button("Weiter ➡️"):
        st.session_state.schritt = "tag2_ende"
        st.rerun()

elif st.session_state.schritt == "tag2_gesund_a":
    st.write("Du reißt mit voller Kraft an der Tür, jedoch ohne Erfolg.")
    st.write("Als du die Tür danach untersuchst, findest du ein kleines Schloss.")
    st.write(
        "Du untersuchst das Zimmer, mit der Hoffnung einen Schlüssel zu finden, jedoch ohne Erfolg. "
        "Die Zeit vergeht schneller als du denkst, bevor es schon wieder Abend ist."
    )
    if st.button("Weiter ➡️"):
        st.session_state.schritt = "tag2_ende"
        st.rerun()

elif st.session_state.schritt == "tag2_gesund_b":
    st.write("Als du die Tür untersuchst, findest du ein kleines Schloss.")
    st.write(
        "Du untersuchst weiterhin das Zimmer, mit der Hoffnung einen Schlüssel zu finden, jedoch ohne Erfolg. "
        "Die Zeit vergeht schneller als du denkst, bevor es schon wieder Abend ist."
    )
    if st.button("Weiter ➡️"):
        st.session_state.schritt = "tag2_ende"
        st.rerun()

elif st.session_state.schritt == "tag2_ende":
    st.divider()
    st.subheader("🌙 ~ TAG 2 IST VORBEI ~")
    if st.button("☀️ Weiter zu Tag 3 ➡️", use_container_width=True):
        st.session_state.schritt = "tag3_start"
        st.rerun()

# ==========================================
# TAG 3
# ==========================================

elif st.session_state.schritt == "tag3_start":
    st.subheader("☀️ ~ TAG 3 BEGINNT ~")

        # Wenn man die Wunde hatte und sich an Tag 2 ausgeruht hat (q21 == "D")
    if st.session_state.q21 == "D":
        st.write(
            "Wie gestern wecken dich die leichten Sonnenstrahlen und der entsetzliche Geruch dieses Raumes. "
            "Du fühlst dich dadurch, dass du dich ausgeruht hast, schon viel besser. "
            "Deine Wunde sieht viel besser aus und scheint nicht mehr zu brennen. "
            "Als du dich streckst, bemerkst du eine Tür."
        )
        st.write(
            "Bevor du zur Tür gehst, entscheidest du dich, den Rest des Zimmers zu untersuchen "
            "und findest dabei eine Box auf einem Schrank. Du holst sie runter und findest eine Tasche "
            "und eine Taschenlampe in der Box. Mit den neu gefundenen Sachen entscheidest du dich, zur Tür zu gehen."
        )
        st.write("Du versuchst die Tür zu öffnen, reißt mit voller Kraft an ihr, jedoch ohne Erfolg.")
        st.write("In deinem Augenwinkel funkelt etwas. Du schaust runter und bemerkst ein kleines Schloss.")

        if st.button("🎒 Sachen einpacken & weiter ➡️"):
            if "Taschenlampe" not in st.session_state.inventar:
                st.session_state.inventar.append("Taschenlampe")
            if "Wunde" in st.session_state.zustand:
                st.session_state.zustand.remove("Wunde")
                st.session_state.zustand.append("Fast verheilt")
            st.session_state.schritt = "tag3_ende"
            st.rerun()

    # Alle außer Ausruhende
    else:
        st.write(
            "Wie gestern wecken dich die leichten Sonnenstrahlen und der entsetzliche Geruch dieses Raumes. "
            "Du streckst dich und bemerkst beim Betrachten des Raumes etwas Weißes unter dem Schrank. "
            "Als du aufstehst und das weiße Etwas rausziehst, findest du eine Bandage."
        )
        st.success("🩹 **Du hast jetzt eine Bandage**")

        # Verletzte, die an Tag 2 untersucht haben (q21 == "C")
        if st.session_state.q21 == "C":
            st.write("Du wickelst die Bandage um deine verletzte Hand, um sie zu schützen.")
            st.info("💚 **Du bist jetzt geheilt**")

        if st.button("Bandage nehmen & weiter ➡️"):
            if st.session_state.q21 == "C":
                if "Wunde" in st.session_state.zustand:
                    st.session_state.zustand.remove("Wunde")
                st.session_state.zustand.append("Geheilt")
            else:
                if "Bandage" not in st.session_state.inventar:
                    st.session_state.inventar.append("Bandage")
            st.session_state.schritt = "tag3_ende"
            st.rerun()

elif st.session_state.schritt == "tag3_ende":
    st.divider()
    st.subheader("🌙 ~ TAG 3 IST VORBEI ~")
    st.write("*(Fortsetzung folgt an Tag 4...)*")
    if st.button("🔄 Spiel von vorne starten"):
        st.session_state.schritt = "start"
        st.session_state.inventar = []
        st.session_state.zustand = []
        st.session_state.name = ""
        st.session_state.q1 = ""
        st.session_state.q21 = ""
        st.rerun()
    import streamlit as st
import random

st.set_page_config(page_title="Flucht vor Prof. Drone (Tag 3–6)", page_icon="cover.jpeg")

def spiel_zuruecksetzen():
    st.session_state.schritt = "start_setup"
    st.session_state.inventar = ["Taschenlampe"]
    st.session_state.zustand = []
    st.session_state.name = ""
    st.session_state.q1 = ""
    st.session_state.q21 = ""
    st.session_state.q23 = ""
    st.session_state.wei = ""
    st.session_state.q25 = ""
    st.session_state.wuerfel = None
    st.session_state.code_versuche = 0

if "schritt" not in st.session_state:
    spiel_zuruecksetzen()

with st.sidebar:
    if st.button("🔄 Spiel komplett neu starten"):
        spiel_zuruecksetzen()
        st.rerun()

st.title("🔦 Flucht vor Prof. Drone (Tag 3–6)")

if st.session_state.schritt != "start_setup" and (st.session_state.inventar or st.session_state.zustand):
    col1, col2 = st.columns(2)
    with col1:
        if st.session_state.inventar:
            st.info("🎒 **Tasche:** " + ", ".join(st.session_state.inventar))
    with col2:
        if st.session_state.zustand:
            st.warning("❤️ **Zustand:** " + ", ".join(st.session_state.zustand))

st.divider()

# ==========================================
# VORBEREITUNG (DAMIT TAG 3-6 ALLEINE FUNKTIONIERT)
# ==========================================

if st.session_state.schritt == "start_setup":
    st.image("cover.jpeg", use_container_width=True)
    st.subheader("Bevor Tag 3 startet: Was ist bisher passiert?")
    
    name_eingabe = st.text_input("1. Wie ist dein Name?", value=st.session_state.name)
    
    tag1_wahl = st.radio(
        "2. Was hast du an Tag 1 gemacht?",
        [
            "🪟 (A) Versucht aus dem Fenster zu klettern (du hast eine Wunde)",
            "🔍 (B) Den Raum erkundet (du bist unverletzt & hast die Taschenlampe)"
        ]
    )
    
    if st.button("☀️ Tag 3 starten ➡️", use_container_width=True):
        if name_eingabe.strip() == "":
            st.warning("Bitte gib zuerst deinen Namen ein!")
        else:
            st.session_state.name = name_eingabe.strip()
            if "(A)" in tag1_wahl:
                st.session_state.q1 = "A"
                st.session_state.zustand = ["Wunde"]
                st.session_state.inventar = []
                st.session_state.schritt = "tag3_start"
            else:
                st.session_state.q1 = "B"
                st.session_state.zustand = []
                st.session_state.inventar = ["Taschenlampe"]
                st.session_state.schritt = "tag3_ereignis"
            st.rerun()

# ==========================================
# TAG 3
# ==========================================

elif st.session_state.schritt == "tag3_start":
    st.subheader("☀️ ~ TAG 3 BEGINNT ~")
    st.write("**Was hast du letztes Mal (an Tag 2) gemacht?**")
    if st.button("🔍 (C) Du hast das Zimmer erkundet", use_container_width=True):
        st.session_state.q21 = "C"
        if "Taschenlampe" not in st.session_state.inventar:
            st.session_state.inventar.append("Taschenlampe")
        st.session_state.schritt = "tag3_ereignis"
        st.rerun()
    if st.button("🛏️ (D) Du hast dich von deiner Verletzung erholt", use_container_width=True):
        st.session_state.q21 = "D"
        st.session_state.schritt = "tag3_ereignis"
        st.rerun()

elif st.session_state.schritt == "tag3_ereignis":
    st.subheader("☀️ ~ TAG 3 BEGINNT ~")

    if st.session_state.q1 == "A" and st.session_state.q21 == "D":
        st.write(
            "Wie gestern wecken dich die leichten Sonnenstrahlen und der entsetzliche Geruch dieses Raumes. "
            "Du fühlst dich dadurch, dass du dich ausgeruht hast, schon viel besser. Deine Wunde sieht viel besser aus "
            "und scheint nicht mehr zu brennen. Als du dich streckst, bemerkst du eine Tür."
        )
        st.write(
            "Bevor du zur Tür gehst, entscheidest du dich, den Rest des Zimmers zu untersuchen und findest dabei "
            "eine Box auf einem Schrank. Du holst sie runter und findest eine Tasche und eine Taschenlampe in der Box. "
            "Mit den neu gefundenen Sachen entscheidest du dich, zur Tür zu gehen."
        )
        st.write("Du versuchst die Tür zu öffnen, reißt mit voller Kraft an ihr, jedoch ohne Erfolg.")
        st.write("In deinem Augenwinkel funkelt etwas. Du schaust runter und bemerkst ein kleines Schloss.")

    else:
        st.write(
            "Wie gestern wecken dich die leichten Sonnenstrahlen und der entsetzliche Geruch dieses Raumes. "
            "Du streckst dich und bemerkst beim Betrachten des Raumes etwas Weißes unter dem Schrank. "
            "Als du aufstehst und das weiße Etwas rausziehst, findest du eine Bandage."
        )
        st.success("🩹 **Du hast jetzt eine Bandage**")

        if st.session_state.q1 == "A" and st.session_state.q21 == "C":
            st.write("Du wickelst die Bandage um deine verletzte Hand, um sie zu schützen.")
            st.info("💚 **Du bist jetzt geheilt**")

    st.divider()
    st.write(
        "Du klopfst den ganzen Raum ab und findest eine lose Diele. Du biegst sie nach oben und findest einen im Staub liegenden Schlüssel. "
        "Du greifst ihn sofort und springst vor Freude in die Luft. Du rennst zur Tür, benutzt den Schlüssel und öffnest sie. "
        "Du dachtest schon: *'Ich bin frei!'* Dabei bist du nur in einem anderen Raum. Dieser ist aber größer, stinkt nicht und hat ein besseres Bett. "
        "Genau in dem Moment, als du das Bett siehst, fühlst du dich extrem müde und entscheidest schlafen zu gehen."
    )
    st.divider()
    st.subheader("🌙 ~ TAG 3 IST VORBEI ~")

    if st.button("☀️ Weiter zu Tag 4 ➡️", use_container_width=True):
        if st.session_state.q1 == "A" and st.session_state.q21 == "D":
            if "Taschenlampe" not in st.session_state.inventar:
                st.session_state.inventar.append("Taschenlampe")
        elif st.session_state.q1 == "A" and st.session_state.q21 == "C":
            if "Wunde" in st.session_state.zustand:
                st.session_state.zustand.remove("Wunde")
            if "Geheilt" not in st.session_state.zustand:
                st.session_state.zustand.append("Geheilt")
        else:
            if "Bandage" not in st.session_state.inventar:
                st.session_state.inventar.append("Bandage")
        st.session_state.schritt = "tag4_start"
        st.rerun()

# ==========================================
# TAG 4
# ==========================================

elif st.session_state.schritt == "tag4_start":
    st.subheader("☀️ ~ TAG 4 BEGINNT ~")
    st.write("**Es ist der nächste Tag, du stehst auf. Was möchtest du machen?**")

    if st.button("🔍 (A) Den Raum erkunden", use_container_width=True):
        st.session_state.q23 = "A"
        st.session_state.schritt = "tag4_ergebnis"
        st.rerun()

    if st.button("💡 (B) Versuchen die Lampe anzumachen", use_container_width=True):
        st.session_state.q23 = "B"
        st.session_state.schritt = "tag4_ergebnis"
        st.rerun()

elif st.session_state.schritt == "tag4_ergebnis":
    st.subheader("☀️ ~ TAG 4 ~")

    if st.session_state.q23 == "A":
        st.write("Du schaust dir den Raum genau an, du entdeckst eine weitere Tür, du ziehst daran – es tut sich nichts.")
        st.write("Als du frustriert weggehst, verletzt du dich an einer rumliegenden Glasscherbe an deinem Knöchel.")
        st.error("🩸 **Du bist jetzt verletzt**")

    elif st.session_state.q23 == "B":
        st.write(
            "Zuerst suchst du einen Lichtschalter. Als du ihn drückst, *leuchtet die Lampe ganz kurz auf*. "
            "In dem Moment, als das Licht angeht, siehst du plötzlich eine weitere Tür. Doch das Licht hält nur kurz, "
            "es zischt und das Licht ist aus. *Es ist wieder dunkel.*"
        )
        st.write("Als du dich umdrehst, trifft dich etwas am Knöchel.")
        st.error("🩸 **Du bist jetzt verletzt**")

    st.divider()

    if st.session_state.q1 == "B":
        st.write("Du erinnerst dich an deine Bandage, welche du eingesteckt hattest. Du holst sie aus deiner Tasche und wickelst sie um.")
        st.success("💚 **Du bist geheilt**")
        st.write("Glücklich über die Heilung gehst du ins Bett.")
    else:
        st.write("Du überlegst, ob du eine Bandage hast, aber du hast sie schon benutzt (oder keine mehr).")
        st.write("Obwohl du etwas enttäuscht warst, gehst du ins Bett.")

    st.divider()
    st.subheader("🌙 ~ TAG 4 IST VORBEI ~")

    if st.button("☀️ Weiter zu Tag 5 ➡️", use_container_width=True):
        if st.session_state.q1 == "B":
            if "Bandage" in st.session_state.inventar:
                st.session_state.inventar.remove("Bandage")
            if "Geheilt" not in st.session_state.zustand:
                st.session_state.zustand.append("Geheilt")
        else:
            st.session_state.zustand = ["Verletzt (Knöchel)"]
        st.session_state.schritt = "tag5_start"
        st.rerun()

# ==========================================
# TAG 5
# ==========================================

elif st.session_state.schritt == "tag5_start":
    st.subheader("☀️ ~ TAG 5 BEGINNT ~")

    if st.session_state.q1 == "A":
        st.write("Als du morgens aufwachst, ist das Licht an – das, welches die kaputte Birne hatte. Als du aufstehst, siehst du einen Brief, darin steht:")
        st.info(
            "✉️ *„Mit deiner Verletzung kommst du nicht weiter, aber du könntest mein Versuchskaninchen werden. "
            "Da ich heute gute Laune habe, gebe ich dir eine letzte Chance:\n\n"
            "Alles ist relativ easy. Du musst einen 10-seitigen Würfel werfen:\n"
            "- Bei einer **geraden Zahl** wirst du frei kommen, musst aber einen Trank trinken, der dich alles vergessen lässt.\n"
            "- Bei einer **ungeraden Zahl** wirst du mir für meine Versuche dienen und nie wieder nach draußen kommen.\n\n"
            "Du hast also die Wahl haha oder das Glück, oder du solltest lieber kein Pech haben HAHAHA!\n\n"
            "Mit den allerfreundlichsten Grüßen,\nP.S. Prof. Drone“*"
        )

        if st.session_state.wuerfel is None:
            if st.button("🎲 10-seitigen Würfel werfen!", use_container_width=True):
                st.session_state.wuerfel = random.randint(1, 10)
                st.rerun()
        else:
            st.subheader(f"🎲 Du hast gewürfelt: **{st.session_state.wuerfel}**")

            if st.session_state.wuerfel % 2 == 0:
                st.success("Du hast es geschafft! Trinke den Trank, vergiss alles und sei 'frei'.")
                st.write("**Trinkst du den Trank?**")
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("🧪 (A) Ja", use_container_width=True):
                        st.session_state.schritt = "ende_trank_ja"
                        st.rerun()
                with col2:
                    if st.button("🚫 (B) Nein, auf gar keinen Fall", use_container_width=True):
                        st.session_state.schritt = "ende_trank_nein"
                        st.rerun()
            else:
                st.error("Du hast leider eine ungerade Zahl gewürfelt!")
                st.write("„Du bist, solange ich dich brauche, mein Versuchskaninchen und kannst mir nie mehr entkommen!“")
                st.write("Du hast es leider nicht geschafft – versuch es erneut! Wähle das nächste Mal weiser, sei sicher: Du kannst es schaffen!")
                st.info("💌 *P.S. Liebe Grüße: Anna, Emilia, Danil*")
                if st.button("🔄 Spiel von vorne starten", use_container_width=True):
                    spiel_zuruecksetzen()
                    st.rerun()

    else:
        st.write("Als du aufwachst, hast du Licht. Sofort schreckst du hoch, du siehst einen Brief. Du öffnest ihn, da drinnen steht:")
        st.info(
            f"✉️ *„Hallo {st.session_state.name},\n\n"
            "du bist gesund und unverletzt, pass auf dich auf. Du hast aber noch gute Chancen frei zu kommen. "
            "Sei dir nur eins bewusst: Wenn du frei sein solltest, wirst du alles hier Erlebte vergessen haben, also pass auf dich auf!\n\n"
            "P.S. Prof. Drone.“*"
        )
        st.write("Sofort willst du weitermachen, also gehst du zur Tür. Da du jetzt Licht hast, kannst du endlich sehen und verletzt dich nicht wieder. Du versuchst nun, einen Schlüssel zu finden.")
        st.write("**Wo möchtest du suchen?**")

        if st.button("🧱 (A) Den Boden absuchen", use_container_width=True):
            st.session_state.wei = "A"
            st.session_state.schritt = "tag5_raetsel"
            st.rerun()
        if st.button("🧱 (B) Die Wände absuchen", use_container_width=True):
            st.session_state.wei = "B"
            st.session_state.schritt = "tag5_raetsel"
            st.rerun()

elif st.session_state.schritt == "ende_trank_ja":
    st.balloons()
    st.success("🎉 **DU BIST FREI!**")
    st.write("Du trinkst den Trank, schließt die Augen – und bist endlich entkommen.")
    if st.button("🔄 Spiel von vorne starten", use_container_width=True):
        spiel_zuruecksetzen()
        st.rerun()

elif st.session_state.schritt == "ende_trank_nein":
    st.error("💀 **GAME OVER**")
    st.write("„Du bist, solange ich dich brauche, mein Versuchskaninchen und kannst mir nie mehr entkommen!“")
    if st.button("🔄 Spiel von vorne starten", use_container_width=True):
        spiel_zuruecksetzen()
        st.rerun()

elif st.session_state.schritt == "tag5_raetsel":
    st.subheader("🧩 Das geheime Rätsel")

    if st.session_state.wei == "A":
        st.write("Du hast Glück! Du hast eine kaputte Fliese gefunden. Als du sie anhebst, konntest du deinen Augen nicht trauen.")
    elif st.session_state.wei == "B":
        st.write("Dir fällt ein komischer Ziegel auf. Als du ihn rausholst, bist du verwundert.")

    st.write("Du findest keinen Schlüssel, nur einen Hinweis, dass es einen versteckten Tresor gibt, welcher einen dreistelligen Code hat... und ein Rätsel:")

    st.info(
        "**Löse die Aufgaben für den 3-stelligen Code:**\n"
        "- **1. Ziffer:** `(12 + 4) / 4`\n"
        "- **2. Ziffer:** `(125 + 75) / 100`\n"
        "- **3. Ziffer:** `3 * 6 - 9`"
    )

    geheimer_code = "429"
    code_eingabe = st.text_input("Gib den 3-stelligen Code ein:", max_chars=3)

    if st.button("Code prüfen"):
        if code_eingabe.strip() == geheimer_code:
            st.success("✅ Richtig! Der Code lautet **429**!")
            st.session_state.schritt = "tag5_ende"
            st.rerun()
        else:
            st.session_state.code_versuche += 1
            if st.session_state.code_versuche >= 3:
                st.warning("Du hast 3 Mal falsch geraten, aber nach langem Grübeln kommst du doch noch auf die Lösung: **429**.")
                st.session_state.schritt = "tag5_ende"
                st.rerun()
            else:
                st.error(f"❌ Falsch! Probier nochmal (Versuch {st.session_state.code_versuche} von 3).")

elif st.session_state.schritt == "tag5_ende":
    st.write("Müde aber glücklich gehst du schlafen – das Rätsel hat dich müde gemacht. Morgen musst du den Tresor finden.")
    st.divider()
    st.subheader("🌙 ~ TAG 5 IST VORBEI ~")
    if st.button("☀️ Weiter zu Tag 6 ➡️", use_container_width=True):
        st.session_state.schritt = "tag6_start"
        st.rerun()

# ==========================================
# TAG 6
# ==========================================

elif st.session_state.schritt == "tag6_start":
    st.subheader("☀️ ~ TAG 6 BEGINNT ~")
    st.write("Du wachst auf, du hoffst, heute ist dein letzter Tag hier. Also stehst du motiviert auf, um den Tresor zu finden. Deinen Code konntest du dir merken, er lautet: **429**.")
    st.write("**Du überlegst, wo du suchen willst?**")

    if st.button("🛏️ (A) Unter deinem Bett", use_container_width=True):
        st.session_state.q25 = "A"
        st.session_state.schritt = "tag6_tresor"
        st.rerun()

    if st.button("🚪 (B) In dem großen Schrank", use_container_width=True):
        st.session_state.q25 = "B"
        st.session_state.schritt = "tag6_tresor"
        st.rerun()

elif st.session_state.schritt == "tag6_tresor":
    st.subheader("🔐 Der Tresor")

    if st.session_state.q25 == "A":
        st.write("Tatsächlich! Du findest den Tresor unter dem Bett, ganz in der Ecke an der Wand.")
    elif st.session_state.q25 == "B":
        st.write("In der Tat ganz langweilig – wie in einem Hotel steht da der Tresor im Schrank.")

    st.write("*Schnell tippst du den Code ein...*")
    tresor_eingabe = st.text_input("Gib den Tresor-Code ein:", max_chars=3)

    if st.button("🔓 Tresor öffnen"):
        if tresor_eingabe.strip() == "429":
            st.session_state.schritt = "tag6_ende"
            st.rerun()
        else:
            st.error("❌ Der Tresor piept rot – denk an deinen gemerkten Code (429)!")

elif st.session_state.schritt == "tag6_ende":
    st.balloons()
    st.write(
        "Ein Piep – du hattest schon Angst, dass der Code falsch ist und alles umsonst gewesen war. "
        "Doch *plang*, der Tresor öffnet sich mit einem Ruck! Drinnen liegt ein Schlüssel. "
        "Du rennst zur Tür, versuchst den Schlüssel – und die Tür ist auf!"
    )
    st.write("Du bist in einem kleinen neuen Raum, darinnen ist nur ein Brief. Du öffnest ihn gespannt:")
    st.info(
        f"✉️ *„Lieber {st.session_state.name},\n\n"
        "du hast es geschafft, gut gemacht, du bist nun frei! Die Tür ist offen, aber wundere dich nicht: "
        "Sobald du hindurchgehst, wirst du Zuhause in deinem Bett liegen und dich an nichts mehr erinnern können.\n\n"
        "P.S. Grüße Prof. Drone.“*"
    )
    st.success("🎉 **Du gehst durch die Tür und bist FREI! – ENDE**")

    if st.button("🔄 Spiel von vorne starten", use_container_width=True):
        spiel_zuruecksetzen()
        st.rerun()    