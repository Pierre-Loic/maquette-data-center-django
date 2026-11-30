from django.views.generic import TemplateView

from agentique import moteur as agent
from energie import moteur as energie
from prompt import simulation as prompt

# Les 4 activités du TD (version anglaise pour élèves ingénieurs).
ACTIVITES = [
    {
        "slug": "histoire",
        "titre": "AI through time",
        "accroche": "From 1642 to today",
        "url": "histoire:index",
        "icone": "salon/icones/histoire.svg",
    },
    {
        "slug": "energie",
        "titre": "How much energy does AI use?",
        "accroche": "The energy cost of a prompt",
        "url": "energie:index",
        "icone": "salon/icones/energie.svg",
    },
    {
        "slug": "prompt",
        "titre": "The life of a prompt",
        "accroche": "From prefill to decode",
        "url": "prompt:index",
        "icone": "salon/icones/prompt.svg",
    },
    {
        "slug": "agentique",
        "titre": "AI that acts",
        "accroche": "LLM agents and tool calls",
        "url": "agentique:index",
        "icone": "salon/icones/agentique.svg",
    },
]


class AccueilView(TemplateView):
    template_name = "salon/accueil.html"

    def get(self, request, *args, **kwargs):
        # Retour à l'accueil : les activités repartiront de leur écran initial
        # (une génération en cours sur les Raspberry Pi n'est pas interrompue).
        prompt.oublier()
        energie.oublier()
        agent.oublier()
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["activites"] = ACTIVITES
        return context
