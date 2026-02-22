import flet as ft

def usuarios_view(page: ft.Page):

    nombre = ft.TextField(label="Nombre completo", expand=1, border_radius=8)
    correo = ft.TextField(label="Correo electrónico", expand=1, border_radius=8)
    rol = ft.Dropdown(
        label="Rol del sistema",
        expand=1,
        border_radius=8,
        options=[
            ft.dropdown.Option("admin"),
            ft.dropdown.Option("empleado"),
        ]
    )

    form_card = ft.Card(
        elevation=2,
        content=ft.Container(
            padding=20,
            content=ft.Column([
                ft.Text("Registrar Usuario", size=18, weight="bold"),
                ft.Row([nombre, correo, rol]),
                ft.Row([
                    ft.ElevatedButton("Guardar", icon=ft.Icons.SAVE, bgcolor=ft.Colors.GREEN, color=ft.Colors.WHITE),
                    ft.ElevatedButton("Actualizar", icon=ft.Icons.UPDATE, bgcolor=ft.Colors.BLUE, color=ft.Colors.WHITE),
                    ft.ElevatedButton("Eliminar", icon=ft.Icons.DELETE, bgcolor=ft.Colors.RED, color=ft.Colors.WHITE),
                ], alignment=ft.MainAxisAlignment.END),
            ])
        )
    )

    return ft.Column(
        [
            ft.Text("Gestión de Usuarios", size=25, weight="bold", color=ft.Colors.INDIGO_900),
            form_card,
        ],
        expand=True
    )