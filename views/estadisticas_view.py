import flet as ft

def estadisticas_view(page: ft.Page):

    placeholder_card = ft.Card(
        elevation=2,
        expand=True,
        content=ft.Container(
            padding=50,
            alignment=ft.Alignment.CENTER,
            content=ft.Column([
                ft.Icon(ft.Icons.INSERT_CHART_OUTLINED, size=100, color=ft.Colors.GREY_300),
                ft.Text("Las estadísticas estarán disponibles pronto", size=20, weight="bold", color=ft.Colors.GREY_600),
                ft.Text("El backend proveerá los datos para dibujar las gráficas (ej. Flet Matplotlib o flet.LineChart).", color=ft.Colors.GREY_500)
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, alignment=ft.MainAxisAlignment.CENTER)
        )
    )

    return ft.Column(
        [
            ft.Text("Estadísticas del Sistema", size=25, weight="bold", color=ft.Colors.INDIGO_900),
            placeholder_card
        ],
        expand=True
    )