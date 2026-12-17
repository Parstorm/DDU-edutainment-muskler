#De forskellige skærme, som fx introskærm eller andre skærme.
# det her er nyttigt da vi deler spillet i skærme, hvilket giver os lov til at transfer
#imellem dem nemt.
from nicegui import ui

from ui.components import (
    skilt,
    baggrundintro,
    informationstekst,
    valgknapper,
    leaderboardsignaler
)


def introduktionsskaerm():
    baggrundintro()

    with ui.column().classes(
        'w-full min-h-screen items-center'
    ):
        skilt()

        ui.space().classes('h-20')

        informationstekst()

        valgknapper()

        leaderboardsignaler()
