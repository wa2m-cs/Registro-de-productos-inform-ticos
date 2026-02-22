import flet as ft

def equipos_view(page: ft.Page):

    nombre = ft.TextField(label="Nombre", expand=True, border_radius=8)
    codigo = ft.TextField(label="Código Inventario", expand=True, border_radius=8)
    modelo = ft.TextField(label="Modelo", expand=True, border_radius=8)
    serie = ft.TextField(label="Número Serie", expand=True, border_radius=8)

    tabla = ft.DataTable(
        expand=True,
        columns=[
            ft.DataColumn(ft.Text("Nombre", weight="bold")),
            ft.DataColumn(ft.Text("Código", weight="bold")),
            ft.DataColumn(ft.Text("Modelo", weight="bold")),
            ft.DataColumn(ft.Text("Acciones", weight="bold")), 
        ],
        rows=[] 
    )

    form_card = ft.Card(
        elevation=2,
        content=ft.Container(
            padding=20,
            content=ft.Column([
                ft.Text("Registrar Nuevo Equipo", size=18, weight="bold"),
                ft.Row([nombre, codigo]),
                ft.Row([modelo, serie]),
                ft.Row([
                    ft.ElevatedButton("Guardar", icon=ft.Icons.SAVE, bgcolor=ft.Colors.GREEN, color=ft.Colors.WHITE),
                    ft.ElevatedButton("Actualizar", icon=ft.Icons.UPDATE, bgcolor=ft.Colors.BLUE, color=ft.Colors.WHITE),
                    ft.ElevatedButton("Eliminar", icon=ft.Icons.DELETE, bgcolor=ft.Colors.RED, color=ft.Colors.WHITE),
                ], alignment=ft.MainAxisAlignment.END),
            ])
        )
    )

    table_card = ft.Card(
        elevation=2,
        expand=True,
        content=ft.Container(
            padding=20,
            content=ft.Column([
                ft.Text("Listado de Equipos", size=18, weight="bold"),
                ft.ListView([tabla], expand=True) 
            ], expand=True)
        )
    )

    return ft.Column(
        [
            ft.Text("Gestión de Equipos", size=25, weight="bold", color=ft.Colors.INDIGO_900),
            form_card,
            table_card
        ],
        expand=True
    )