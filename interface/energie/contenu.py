"""
L'IA CONSOMME COMBIEN ? — contenu éditable
==========================================

Tout ce qui s'affiche se règle ici :
  - QUESTIONS : les prompts proposés (titre court affiché + prompt envoyé) ;
  - MODELES   : les modèles proposés et leur nom exact dans Ollama
                (doivent être installés sur les 3 Raspberry Pi) ;
  - LONGUEURS : la longueur de réponse demandée (consigne ajoutée au prompt) ;
  - NOMS_PIS  : nom affiché (en anglais) de chaque Pi, dans l'ordre de RASPBERRIES ;
  - les valeurs utilisées pour les calculs d'énergie et de CO₂.
"""

from dashboard.views import POWER_WATTS

# Questions de niveau école d'ingénieur (TD en anglais), autour de l'énergie,
# du matériel et du data center.
QUESTIONS = [
    {"titre": "Self-attention",
     "prompt": "Explain the self-attention mechanism of a Transformer and why its cost grows quadratically with the context length."},
    {"titre": "Inference energy",
     "prompt": "Why does LLM inference consume so much energy, and which hardware or software techniques reduce the energy per token?"},
    {"titre": "Quantization",
     "prompt": "What is the quantization of a neural network (e.g. from 16-bit to 4-bit weights), and what trade-off between accuracy, memory and energy does it involve?"},
    {"titre": "Data center PUE",
     "prompt": "Define the Power Usage Effectiveness (PUE) of a data center and compare air cooling and liquid cooling in terms of PUE."},
    {"titre": "Predictive maintenance",
     "prompt": "How can vibration and temperature data be used with machine learning for the predictive maintenance of an industrial motor?"},
]

MODELES = {
    "Gemma": {"desc": "Google · 270M params", "ollama": "gemma3:270m"},
    "Falcon": {"desc": "TII · 1B params", "ollama": "falcon3:1b"},
    "Ministral": {"desc": "Mistral AI · 3B params", "ollama": "ministral-3:3b"},
}

LONGUEURS = {
    "courte": {"titre": "Short", "consigne": "Answer in English, in 1 to 2 sentences at most."},
    "moyenne": {"titre": "Medium", "consigne": "Answer in English, in one paragraph of about 5 sentences."},
    "longue": {"titre": "Long", "consigne": "Answer in English, in detail, in at least 3 paragraphs."},
}

# Nom affiché de chaque Pi, dans l'ordre de RASPBERRIES (dashboard/views.py)
NOMS_PIS = ["No cooling 🔳", "Passive cooling ♨️", "Active air cooling 🍃"]

# ---- Valeurs utilisées pour les calculs (mêmes que pour la Fête de la science) ----
CALCULS = {
    # Puissance supposée constante d'un Raspberry Pi pendant la génération (W)
    "puissance_pi_w": POWER_WATTS,
    # Énergie d'inférence de ChatGPT : Wh pour 100 tokens générés (estimation)
    "gpt_wh_100_tokens": 0.728,
    # Électricité en France : gCO₂eq par kWh (ADEME, Base Empreinte)
    "co2_g_par_kwh": 41.44,
    # Usage annuel : prompts par jour × jours
    "prompts_par_jour": 50,
    "jours_par_an": 365,
}

# Durée de mesure de la température après la fin de la génération (s) : le Pi
# continue de chauffer quelques secondes après avoir terminé.
MESURE_APRES_S = 10
