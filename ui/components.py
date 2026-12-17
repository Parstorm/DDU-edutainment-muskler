#Selve ui elemeterne laves her
from nicegui import ui

#elementer der laves til introduktionsskærmen:


#Program navn i toppen
def skilt():
    with ui.element("div").classes(
        'w-full flex justify-center items-start pt-12'
    ):
        with ui.element('div').classes(
            'p-9 bg-gray-400 rounded-4xl'
        ):
            ui.label('Muskel Gæt Spil').classes(
                'font-serif italic capitalize text-5xl font-bold text-blue-800 underline'
            )

#Overskrift til siden
def informationstekst():
    ui.label('Hvad vil du lære i dag?').classes(
        'font-serif italic text-3xl '
        'text-green-700 font-bold'
    )

def valgknapper():

    with ui.row().classes(
        'w-full justify-center gap-8 mt-12'
    ):

        # Muskler
        with ui.card().classes(
            'w-64 cursor-pointer hover:scale-105 '
            'transition-transform items-center'
        ):
            ui.image(
                'https://placehold.co/300x200?text=Muskler'
            ).classes('w-full h-40 object-cover')

            ui.label('Muskler').classes(
                'text-2xl font-bold text-blue-800'
            )

            ui.label(
                'Lær kroppens muskler at kende'
            ).classes('text-center')

            ui.button(
                'Start',
                on_click=lambda: ui.notify('Muskler valgt')
            ).classes('bg-blue-600 text-white')


        # Hormoner
        with ui.card().classes(
            'w-64 cursor-pointer hover:scale-105 '
            'transition-transform items-center'
        ):
            ui.image(
                'https://placehold.co/300x200?text=Hormoner'
            ).classes('w-full h-40 object-cover')

            ui.label('Hormoner').classes(
                'text-2xl font-bold text-blue-800'
            )

            ui.label(
                'Lær kroppens hormoner at kende'
            ).classes('text-center')

            ui.button(
                'Start',
                on_click=lambda: ui.notify('Hormoner valgt')
            ).classes('bg-blue-600 text-white')


        # Nervesystemet
        with ui.card().classes(
            'w-64 cursor-pointer hover:scale-105 '
            'transition-transform items-center'
        ):
            ui.image(
                'https://placehold.co/300x200?text=Nervesystemet'
            ).classes('w-full h-40 object-cover')

            ui.label('Nervesystemet').classes(
                'text-2xl font-bold text-blue-800'
            )

            ui.label(
                'Lær nervesystemet at kende'
            ).classes('text-center')

            ui.button(
                'Start',
                on_click=lambda: ui.notify(
                    'Nervesystemet valgt'
                )
            ).classes('bg-blue-600 text-white')



def baggrundintro():
    ui.query('body').classes('bg-gradient-to-t from-blue-400 to-blue-100')

def leaderboardsignaler():

    with ui.label('Scroll ned for at se leaderboardet!').classes(
            "font-serif italic capitalize text-3xl font-bold text-blue-200 underline bottom-10 left-10 fixed"):
        pass