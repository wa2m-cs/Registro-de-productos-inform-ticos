import flet as ft


def main(page: ft.Page):
    page.title = "Menu"
    hola = ft.Text("Hola, bienvenido al menú")
    page.add(hola)


 
ft.run(main)
