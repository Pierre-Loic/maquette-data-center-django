"""
Déroulé des missions de l'agent.

Chaque mission est un générateur Python qui produit les étapes de l'agent :
    pense(...)      réflexion affichée dans la bulle de l'agent
    plan([...])     liste des étapes prévues
    etape(i, etat)  avancement d'une étape du plan ("encours", "fait", "annule")
    appel(...)      appel d'un outil (phase « Agir »)
    resultat(...)   réponse de l'outil + note ajoutée à la mémoire (« Observer »)
    valider(...)    action qui engage l'entreprise : `ok = yield valider(...)`
                    renvoie True si l'humain valide (ou si l'agent est autonome)
    repondre(...)   réponse finale à la personne

Les textes peuvent être modifiés librement. Le raisonnement est scénarisé ;
seule la mission « serveurs » utilise des mesures réelles (températures des
Raspberry Pi), et l'agent décide d'alerter ou non selon ces valeurs.
"""

SEUIL_ALERTE_C = 70


def _duree_lecture(texte: str) -> int:
    """Temps laissé pour lire un texte (ms)."""
    return max(2200, 900 + 38 * len(texte))


def pense(texte, phase="planifier"):
    return {"type": "think", "phase": phase, "text": texte, "d": _duree_lecture(texte)}


def plan(items):
    return {"type": "plan", "phase": "planifier", "items": items, "d": 2200}


def etape(index, etat):
    return {"type": "plan_step", "index": index, "etat": etat, "d": 400}


def appel(outil, texte):
    return {"type": "tool_call", "phase": "agir", "outil": outil, "text": texte, "d": 1700}


def resultat(outil, texte, note):
    return {"type": "tool_result", "phase": "observer", "outil": outil, "text": texte, "note": note,
            "d": _duree_lecture(texte)}


def valider(outil, action):
    return {"type": "validation", "phase": "agir", "outil": outil, "action": action, "d": 600}


def repondre(texte):
    return {"type": "answer", "phase": "repondre", "text": texte}


# --------------------------------------------------------------------------
# Mission 1 : surveiller les serveurs de la maquette (mesures réelles)
# --------------------------------------------------------------------------
def serveurs(temperatures):
    """temperatures : {numéro du Pi: °C ou None si la mesure a échoué}"""
    yield pense("I need to measure the temperature of the 3 servers, compare it with a threshold, "
                "and notify the technician only if necessary.", "comprendre")
    yield plan(["Read the temperatures", "Find the alert threshold", "Compare", "Notify if needed"])

    yield etape(0, "encours")
    yield appel("capteurs", "read_temperatures(rack=\"mockup\")")
    mesures = {pi: t for pi, t in temperatures.items() if t is not None}
    if not mesures:
        yield resultat("capteurs", "No response from the sensors.", "Sensors unreachable")
        yield etape(0, "annule")
        yield pense("Without measurements I cannot conclude. I will tell the technician "
                    "that the sensors are no longer responding.")
        ok = yield valider("message", "Send an alert: “Mock-up sensors unreachable”")
        if ok:
            yield appel("message", "send_alert(technician, \"Sensors unreachable\")")
            yield resultat("message", "Alert sent.", "Technician notified")
            yield repondre("I could not read the temperatures: the sensors are not responding. "
                           "I have notified the technician.")
        else:
            yield repondre("I could not read the temperatures: the sensors are not responding. "
                           "As requested, I did not notify anyone.")
        return

    texte = " · ".join(f"Pi {pi}: {t:.0f} °C" for pi, t in sorted(mesures.items()))
    yield resultat("capteurs", texte, texte)
    yield etape(0, "fait")

    yield etape(1, "encours")
    yield appel("doc", "search(\"Raspberry Pi maximum CPU temperature\")")
    yield resultat("doc", f"The CPU starts throttling at about 80 °C. Alert recommended from {SEUIL_ALERTE_C} °C.",
                   f"Alert threshold: {SEUIL_ALERTE_C} °C")
    yield etape(1, "fait")

    yield etape(2, "encours")
    chauds = {pi: t for pi, t in mesures.items() if t >= SEUIL_ALERTE_C}
    pi_max, t_max = max(mesures.items(), key=lambda x: x[1])
    if not chauds:
        yield pense(f"The highest temperature is {t_max:.0f} °C (Pi {pi_max}), below the "
                    f"{SEUIL_ALERTE_C} °C threshold. No need to disturb the technician.")
        yield etape(2, "fait")
        yield etape(3, "annule")
        yield repondre(f"All good: the 3 servers are below {SEUIL_ALERTE_C} °C "
                       f"(maximum {t_max:.0f} °C on Pi {pi_max}). I sent no alert.")
        return

    liste = ", ".join(f"Pi {pi}" for pi in sorted(chauds))
    verbe = "are" if len(chauds) > 1 else "is"
    yield pense(f"{liste} {verbe} above {SEUIL_ALERTE_C} °C. "
                "The technician must be notified before the CPU starts throttling.")
    yield etape(2, "fait")
    yield etape(3, "encours")
    ok = yield valider("message", f"Send an alert: “Overheating on {liste}”")
    if ok:
        yield appel("message", f"send_alert(technician, \"Overheating {liste}\")")
        yield resultat("message", "Alert sent to the technician.", "Technician notified")
        yield etape(3, "fait")
        yield repondre(f"Warning: {liste} {verbe} overheating ({t_max:.0f} °C maximum). "
                       "I have notified the technician.")
    else:
        yield etape(3, "annule")
        yield pense("Alert rejected: I will not send anything, but I will report the problem in my answer.")
        yield repondre(f"{liste} {verbe} above {SEUIL_ALERTE_C} °C ({t_max:.0f} °C maximum). "
                       "As requested, I did not send an alert: keep an eye on it.")


# --------------------------------------------------------------------------
# Mission 2 : une machine vibre
# --------------------------------------------------------------------------
def vibration():
    yield pense("Press #3 is vibrating: I need to find the most probable root cause, "
                "then schedule an intervention before it fails.", "comprendre")
    yield plan(["Measure the vibration", "Check the maintenance history", "Find the root cause", "Schedule the intervention"])

    yield etape(0, "encours")
    yield appel("capteurs", "read_sensors(machine=\"press_3\")")
    yield resultat("capteurs", "Vibration: 7.8 mm/s RMS (normal < 4.5) · Bearing housing: 68 °C",
                   "Vibration ×1.7 · hot bearing")
    yield etape(0, "fait")

    yield etape(1, "encours")
    yield appel("gmao", "history(machine=\"press_3\")")
    yield resultat("gmao", "Bearing replaced 14 months ago. Recommended service life: 12 months.",
                   "Bearing is 14 months old (worn?)")
    yield etape(1, "fait")

    yield etape(2, "encours")
    yield appel("doc", "search(\"ISO 10816 high vibration + hot bearing\")")
    yield resultat("doc", "7.8 mm/s = zone C (not acceptable for continuous operation). With a hot bearing: bearing wear likely.",
                   "ISO zone C · probable cause: bearing")
    yield etape(2, "fait")
    yield pense("Three clues agree: the most probable cause is a worn bearing. "
                "I am looking for a slot to replace it.")

    yield etape(3, "encours")
    yield appel("gmao", "schedule(team=\"maintenance\")")
    yield resultat("gmao", "A technician is available tomorrow at 8 am.", "Slot: tomorrow 8 am")
    ok = yield valider("message", "Create a work order: replace press #3 bearing, tomorrow at 8 am")
    if ok:
        yield appel("message", "create_ticket(\"press_3\", \"replace bearing\", \"tomorrow 8 am\")")
        yield resultat("message", "Work order #4127 created.", "Ticket #4127")
        yield etape(3, "fait")
        yield repondre("Probable cause: worn bearing (vibration 7.8 mm/s, ISO zone C, bearing at 68 °C, 14 months old). "
                       "Replacement scheduled tomorrow at 8 am, ticket #4127.")
    else:
        yield etape(3, "annule")
        yield pense("The intervention was not approved. I will give my diagnosis without scheduling anything.")
        yield repondre("Probable cause: worn bearing (vibration 7.8 mm/s, ISO zone C, bearing at 68 °C, 14 months old). "
                       "No intervention scheduled: the team must decide.")


# --------------------------------------------------------------------------
# Mission 3 : commander des pièces
# --------------------------------------------------------------------------
def commande():
    yield pense("I must avoid a filter shortage next month: "
                "check the stock, compute the quantity, choose a supplier, place the order.", "comprendre")
    yield plan(["Check the stock", "Compute the quantity", "Compare suppliers", "Place the order"])

    yield etape(0, "encours")
    yield appel("gmao", "stock(part=\"compressor_filter\")")
    yield resultat("gmao", "In stock: 2 filters. Consumption: 6 per month.", "Stock 2 · demand 6/month")
    yield etape(0, "fait")

    yield etape(1, "encours")
    yield pense("Net need: 6 − 2 = 4 filters for the month. I add a safety stock of 2: 6 filters to order.")
    yield etape(1, "fait")

    yield etape(2, "encours")
    yield appel("doc", "catalogue(part=\"compressor_filter\")")
    yield resultat("doc", "Supplier A: €38 · 2-day lead time. Supplier B: €31 · 10-day lead time.",
                   "A: €38, 2 d · B: €31, 10 d")
    yield pense("B is cheaper, but at 6 filters a month our 2 filters last about 10 days: "
                "we would run out before B delivers. I choose A.")
    yield etape(2, "fait")

    yield etape(3, "encours")
    ok = yield valider("message", "Order 6 filters from supplier A for €228")
    if ok:
        yield appel("message", "order(supplier=\"A\", part=\"filter\", quantity=6)")
        yield resultat("message", "Order #C-882 sent. Delivery in 2 days.", "Order #C-882")
        yield etape(3, "fait")
        yield repondre("I ordered 6 filters from supplier A (€228), delivered in 2 days: "
                       "supplier B was cheaper but its lead time was too long.")
    else:
        yield etape(3, "annule")
        yield pense("Order rejected: I will not place it, and I will summarise my proposal.")
        yield repondre("I propose ordering 6 filters from supplier A (€228, delivered in 2 days). "
                       "Order not placed: it awaits your decision.")


SCENARIOS = {"serveurs": serveurs, "vibration": vibration, "commande": commande}
