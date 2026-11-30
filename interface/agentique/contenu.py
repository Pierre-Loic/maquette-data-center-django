"""
L'IA QUI AGIT — contenu éditable (hors scénarios)
=================================================

  - OUTILS    : les 4 outils dont dispose l'agent (affichés sur le schéma) ;
  - MISSIONS  : les missions proposées ; le déroulé de chacune est écrit dans
                scenarios.py (textes de réflexion, appels d'outils, réponse) ;
  - AUTONOMIES: les deux niveaux d'autonomie ;
  - PHASES    : les étapes de la boucle de l'agent ;
  - INFOS     : les textes des info-bulles du schéma.
"""

# Clé -> nom affiché et description courte (l'ordre est celui du schéma)
OUTILS = {
    "capteurs": {"nom": "Sensors", "desc": "Live machine measurements"},
    "doc": {"nom": "Documentation", "desc": "Datasheets, standards, catalogues"},
    "gmao": {"nom": "CMMS", "desc": "History, stock, schedule"},
    "message": {"nom": "Messaging", "desc": "Alerts, tickets, orders"},
}

# Missions formulées pour des élèves ingénieurs (TD en anglais)
MISSIONS = [
    {
        "cle": "serveurs",
        "titre": "Monitor the servers",
        "objectif": "Read the CPU temperature of the 3 servers in the mock-up rack, compare it with the alert threshold and notify the on-call technician only if a server is overheating.",
    },
    {
        "cle": "vibration",
        "titre": "Abnormal vibration",
        "objectif": "Press #3 shows abnormal vibration. Diagnose the most probable root cause from the available data and schedule the maintenance intervention.",
    },
    {
        "cle": "commande",
        "titre": "Order spare parts",
        "objectif": "Compressor filter stock is almost depleted. Order enough filters for next month, choosing the best trade-off between unit cost and lead time.",
    },
]

AUTONOMIES = {
    "valider": {"titre": "Ask before acting", "desc": "Human-in-the-loop: every action is approved"},
    "autonome": {"titre": "Act alone", "desc": "Fully autonomous: no human check"},
}

PHASES = {
    "comprendre": "Understand",
    "planifier": "Plan",
    "agir": "Act",
    "observer": "Observe",
    "repondre": "Answer",
}

INFOS = {
    "vous": {"t": "You", "w": "You give the agent a mission in plain language. It comes back with a result… or a request for approval."},
    "agent": {"t": "AI agent", "w": "A language model running in a loop: it reasons, picks a tool (function call), reads the result, and repeats until the goal is reached.",
              "r": "On this mock-up, the agent’s reasoning is scripted; the server measurements, however, are real."},
    "pensee": {"t": "Reasoning", "w": "The agent states what it understands and what it will do next. This is generated text, like a chatbot answer."},
    "plan": {"t": "Plan", "w": "The agent breaks the mission into steps and ticks them off as it goes. It can re-plan depending on what it observes."},
    "memoire": {"t": "Working memory", "w": "What the agent has learned through its tools. These notes are fed back into the model’s context at every iteration of the loop."},
    "capteurs": {"t": "Tool: sensors", "w": "Reads live measurements. For the mock-up servers, these are the real Raspberry Pi temperatures."},
    "doc": {"t": "Tool: documentation", "w": "Searches datasheets, standards or catalogues, like an internal search engine (retrieval)."},
    "gmao": {"t": "Tool: CMMS", "w": "Computerised Maintenance Management System: failure history, spare-parts stock, technician schedule, work orders."},
    "message": {"t": "Tool: messaging", "w": "Lets the agent act on the real world: send alerts, create tickets, place orders. Hence the value of human approval."},
    "garde": {"t": "Guardrail", "w": "Before an action that commits the company, the agent asks a human for approval. Without this guardrail, an AI error has real consequences."},
}
