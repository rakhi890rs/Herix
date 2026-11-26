"""
Context processors add variables to EVERY template automatically.
This one supplies the list of states shown in the footer of base.html.
(Registered in settings.py -> TEMPLATES -> OPTIONS -> context_processors.)
"""
from .models import State


def footer_links(request):
    return {'footer_states': State.objects.only('id', 'name')[:6]}
