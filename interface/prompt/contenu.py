"""
LA VIE D'UN PROMPT — contenu éditable
=====================================

Tout ce qui s'affiche sur les deux écrans se règle ici :
  - QUESTIONS : les questions proposées et leur réponse simulée, découpée en
    tokens (garder l'espace en début de token quand il y en a un) ;
    la réponse simulée ne sert qu'en mode démo (Raspberry Pi simulés) ;
  - PRE_PROMPT: consignes ajoutées avant la question envoyée au vrai Pi ;
  - MODELES   : les modèles proposés, leur nom dans Ollama (doit être
    installé sur les 3 Pi) et leurs valeurs simulées pour le mode démo ;
  - PIS       : les Raspberry Pi du mini rack ;
  - PHASES    : le nom des 5 étapes ;
  - NARRATION : les phrases du bandeau « Ce qui se passe » ({...} est remplacé
                par les vraies mesures) ;
  - INFOS     : les textes des info-bulles de l'écran d'observation
                (t = titre, w = à quoi ça sert, m = sur la maquette,
                 r = en vrai, l = limite, facultatif).
"""

# Questions de niveau école d'ingénieur (TD en anglais) : elles portent sur
# ce que le schéma montre (tokens, prefill/decode, RAM, chaleur).
QUESTIONS = [
    {
        "q": "Why is decoding slower than prefill?",
        "a": ["Decoding", " generates", " one", " token", " at", " a", " time", ",", " each", " depending",
              " on", " the", " previous", " ones", ":", " no", " parallelism", "."],
    },
    {
        "q": "What limits LLM inference on a Raspberry Pi?",
        "a": ["Mainly", " memory", " bandwidth", ":", " every", " generated", " token", " reads", " all",
              " the", " weights", " from", " RAM", "."],
    },
    {
        "q": "What is a token for a language model?",
        "a": ["A", " token", " is", " a", " sub", "-word", " unit", ";", " the", " model", " only",
              " reads", " and", " predicts", " token", " IDs", "."],
    },
    {
        "q": "Where does a server's electrical energy go?",
        "a": ["Almost", " all", " of", " it", " becomes", " heat", ",", " which", " the", " cooling",
              " system", " must", " remove", "."],
    },
]

# Consignes ajoutées avant la question (vrais Pi) : réponse très courte, pour
# qu'elle s'affiche vite et tienne dans le schéma.
PRE_PROMPT = (
    "You are a teaching assistant for engineering students. "
    "Answer in English, in a single, very short and technically precise sentence of at most 15 words, "
    "with no list or formatting."
)

# ollama = nom exact du modèle dans Ollama sur les Raspberry Pi.
# fournisseur = entreprise qui a créé le modèle.
# preprompt_cache = tokens du pré-prompt caché que le modèle ajoute lui-même
#   (mesuré sur les Pi : Ministral ajoute ~550 tokens de consignes de Mistral AI,
#    Gemma et Falcon seulement quelques balises de mise en forme).
# Valeurs simulées (mode démo uniquement), mesurées sur les vrais Pi de la maquette :
# ram = part de la RAM occupée (%), load = durée de chargement (ms),
# lecture = vitesse de lecture du prompt hors cache (tokens/s),
# ecriture = vitesse de génération (tokens/s)
MODELES = {
    "Gemma": {"desc": "Google · 270M params", "ollama": "gemma3:270m", "fournisseur": "Google", "preprompt_cache": 0,
              "ram": 8, "load": 2700, "lecture": 330, "ecriture": 27},
    "Falcon": {"desc": "TII · 1B params", "ollama": "falcon3:1b", "fournisseur": "TII", "preprompt_cache": 0,
               "ram": 16, "load": 24600, "lecture": 34, "ecriture": 5.4},
    "Ministral": {"desc": "Mistral AI · 3B params", "ollama": "ministral-3:3b", "fournisseur": "Mistral AI", "preprompt_cache": 552,
                  "ram": 26, "load": 10000, "lecture": 19, "ecriture": 3.2},
}

# Température de repos simulée de chaque Pi (°C)
PIS = {1: 43, 2: 46, 3: 41}

# RAM occupée par le système, hors modèle (%)
RAM_BASE = 3

PHASES = ["Sending", "Tokenization", "Model loading", "Prompt reading (prefill)", "Token generation (decode)"]

NARRATION = {
    "envoi": "Your question is sent to the data center, together with the system pre-prompt.",
    "decoupage": "The text is split into tokens: sub-word units, the only thing the model can read.",
    "preprompt_cache": "{fournisseur} also adds its own hidden pre-prompt, invisible to you: {n} more tokens to read!",
    "chargement": "The {modele} weights are copied from flash storage to RAM…",
    "charge": "Model loaded into RAM in {duree}.",
    "deja_charge": "{modele} is already in RAM: no need to reload it.",
    "lecture": "Prefill: the CPU processes the ~{n} prompt tokens all at once, as a batch of matrix products.",
    "generation": "Prefill done in {duree}. Decode: the model now writes one token at a time, each depending on the previous ones.",
    "generation_sans_duree": "Decode: the model writes the answer one token at a time, each depending on the previous ones.",
    "fin": "Prefill: {v_lecture} tokens/s · Decode: {v_ecriture} tokens/s → decoding is {ratio}× slower than prefill.",
    "fin_cache": "The start of the prompt was already in the KV cache: {relus}. Decode: {v_ecriture} tokens/s.",
    "fin_sans_detail": "Answer completed in {duree}.",
}

INFOS = {
    "c0": {"t": "Pre-prompt (system prompt)", "w": "System instructions added before your question (role, rules, tone).",
           "m": "Fixed text added by Django. Ministral also adds Mistral AI’s hidden pre-prompt (~550 tokens).",
           "r": "Often added on the provider side, invisible to the user… but it still has to be processed, at every request!"},
    "c1": {"t": "History", "w": "Previous exchanges, sent again with every message (LLMs are stateless).",
           "m": "Kept by Django during the session.", "r": "Without it, the model has no idea what was just said. It makes the prompt grow at each turn."},
    "c2": {"t": "Memory", "w": "Information kept from one conversation to the next.",
           "m": "Simulated: no personal data stored.", "r": "Summaries of preferences injected into the context."},
    "c3": {"t": "Prompt", "w": "The chosen question.",
           "m": "Sent by Django to the selected Raspberry Pi.", "r": "Often the smallest part of what is sent."},
    "screen": {"t": "User’s computer", "w": "Where the question is typed and the answer is displayed.",
               "m": "A browser and a local Django server that makes the API calls.",
               "r": "Your laptop or phone."},
    "net": {"t": "Network (RJ45 cable)", "w": "Carries the request, then the tokens back the other way.",
            "m": "An RJ45 Ethernet cable connects the computer to the mini rack.",
            "r": "The Internet: routers, optical fibre, long-distance links."},
    "rack": {"t": "Data center mock-up", "w": "Where the model runs.",
             "m": "Mini rack of 3 Raspberry Pis running FastAPI and Ollama.",
             "r": "Server halls with high-power supply and cooling (several MW)."},
    "entry": {"t": "Entry point (FastAPI)", "w": "Receives the request, checks it, forwards it to the model.",
              "m": "A FastAPI API on the selected Raspberry Pi.",
              "r": "Load balancers, request queues, safety filters."},
    "flash": {"t": "Flash storage", "w": "Persistent storage of the selected model’s weight file.",
              "m": "The Pi’s SD card or SSD.", "r": "Fast disks, mostly used at deployment time."},
    "ram": {"t": "RAM", "w": "The whole model must fit in it to compute fast. The percentage shows how much RAM is used.",
            "m": "RAM of the selected Pi, measured live (simulated in demo mode). Switching model forces a reload.",
            "r": "GPU memory (HBM), with a much higher bandwidth.", "l": "Bottleneck: flash → RAM transfer rate when loading"},
    "cpu": {"t": "CPU", "w": "Computes the answer, token after token. It heats up and raises its clock frequency under load.",
            "m": "CPU of the selected Pi: temperature, frequency and load measured live (simulated in demo mode).",
            "r": "GPUs or dedicated accelerators, very power-hungry and very hot.", "l": "Bottleneck: CPU compute power"},
    "tokens": {"t": "Tokens", "w": "Sub-word units: the only thing the model reads and writes. Purple: prompt being read; red: answer being written.",
               "m": "Simplified tokenization for display; token counts and durations come from the Pi.",
               "r": "Services limit and bill usage by the token."},
    "p0": {"t": "1 · Sending", "w": "The question is sent with pre-prompt, history and memory, at every message.",
           "m": "Django builds the request and calls the Pi’s API.", "r": "Sent over the Internet to the service."},
    "p1": {"t": "2 · Tokenization", "w": "The text (pre-prompt + question) is split into tokens, mapped to integer IDs.",
           "m": "Ollama tokenizes the prompt on the Pi. One request at a time.",
           "r": "A load balancer first picks a free server, sometimes after a queue."},
    "p2": {"t": "3 · Model loading", "w": "The model weights move from flash storage to RAM. Skipped if they are already there.",
           "m": "The Pi keeps a model in RAM for 30 min. Duration measured on the Pi.",
           "r": "Models are permanently loaded in the accelerators’ memory.",
           "l": "Bottleneck: flash → RAM transfer rate"},
    "p3": {"t": "4 · Prompt reading (prefill)", "w": "The model processes all prompt tokens at once, in parallel (matrix–matrix products): it is fast and compute-bound.",
           "m": "Duration and number of tokens measured by Ollama on the Pi.",
           "r": "GPUs prefill prompts of thousands of tokens in a fraction of a second; the result is stored in the KV cache."},
    "p4": {"t": "5 · Token generation (decode)", "w": "The model writes the answer one token at a time: each token depends on all the previous ones, so it cannot be parallelised. Every token requires reading all the weights: it is memory-bound and the slowest step.",
           "m": "Each token is sent to the screen as soon as it is computed (streaming). Speed measured on the Pi.",
           "r": "Same principle, hence the “someone typing live” effect.",
           "l": "Bottleneck: CPU compute power and RAM bandwidth"},
}
