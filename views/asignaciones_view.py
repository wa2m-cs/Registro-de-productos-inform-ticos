import flet as ft

def asignaciones_view(page: ft.Page):

    equipo = ft.TextField(label="ID o Nombre del Equipo", expand=1, border_radius=8)
    usuario = ft.TextField(label="ID o Nombre del Usuario", expand=1, border_radius=8)
    fecha = ft.TextField(label="Fecha Asignación (YYYY-MM-DD)", expand=1, border_radius=8, icon=ft.Icons.CALENDAR_TODAY)

    form_card = ft.Card(
        elevation=2,
        content=ft.Container(
            padding=20,
            content=ft.Column([
                ft.Text("Nueva Asignación", size=18, weight="bold"),
                ft.Row([equipo, usuario]),
                ft.Row([fecha, ft.Container(expand=1)]), # Truco para que la fecha no ocupe toda la pantalla
                ft.Row([
                    ft.ElevatedButton("Asignar Equipo", icon=ft.Icons.ASSIGNMENT_TURNED_IN, bgcolor=ft.Colors.INDIGO, color=ft.Colors.WHITE),
                ], alignment=ft.MainAxisAlignment.END)
            ])
        )
    )

    return ft.Column(
        [
            ft.Text("Asignaciones", size=25, weight="bold", color=ft.Colors.INDIGO_900),
            form_card
        ],
        expand=True
    )