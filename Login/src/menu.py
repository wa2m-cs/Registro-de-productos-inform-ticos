import flet as ft


def main(page: ft.Page):
    def menu_view(page: ft.Page) -> ft.View:
        return ft.View(
            "/menu",
            controls=[
                ft.Column(
                    [
                        ft.Text("✅ MENÚ", size=26, weight="bold"),
                        ft.Text("Ya entraste al menú, brodi."),
                        ft.Button("Volver", on_click=lambda e: page.go("/")),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                )
            ],
            vertical_alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )


 
ft.run(main)
