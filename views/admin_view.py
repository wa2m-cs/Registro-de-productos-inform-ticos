import flet as ft
from views.equipos_view import equipos_view
from views.usuarios_view import usuarios_view
from views.asignaciones_view import asignaciones_view
from views.estadisticas_view import estadisticas_view

def admin_view(page: ft.Page):

    content = ft.Container(expand=True, padding=20)
    content.content = equipos_view(page)

    def cambiar_contenido(vista):
        content.content = vista
        page.update()

    async def cerrar_sesion(e):
        page.rol = None
        await page.push_route("/")

    header = ft.Container(
        padding=ft.padding.symmetric(horizontal=20, vertical=15),
        bgcolor=ft.Colors.INDIGO_900,
        content=ft.Row(
            [
                ft.Row([
                    ft.Image(
                        src="logo.png",
                        width=40,
                        height=40,
                        fit=ft.BoxFit.CONTAIN, 
                    ),
                    ft.Text("Panel Administrador", size=22, weight="bold", color=ft.Colors.WHITE),
                ]),
                ft.Container(expand=True),
                ft.ElevatedButton(
                    "Cerrar sesión",
                    icon=ft.Icons.LOGOUT,
                    on_click=cerrar_sesion,
                    style=ft.ButtonStyle(color=ft.Colors.RED_100, bgcolor=ft.Colors.TRANSPARENT)
                )
            ]
        )
    )

    return ft.View(
        route="/admin",
        padding=0,
        bgcolor=ft.Colors.BLUE_GREY_50,
        controls=[
            header,
            ft.Row(
                [
                    ft.Container(
                        bgcolor=ft.Colors.WHITE,
                        content=ft.NavigationRail(
                            selected_index=0,
                            label_type=ft.NavigationRailLabelType.ALL,
                            min_width=100,
                            min_extended_width=200,
                            indicator_color=ft.Colors.INDIGO_100,
                            destinations=[
                                ft.NavigationRailDestination(icon=ft.Icons.COMPUTER, label="Equipos"),
                                ft.NavigationRailDestination(icon=ft.Icons.PEOPLE, label="Usuarios"),
                                ft.NavigationRailDestination(icon=ft.Icons.ASSIGNMENT, label="Asignaciones"),
                                ft.NavigationRailDestination(icon=ft.Icons.BAR_CHART, label="Estadísticas"),
                            ],
                            on_change=lambda e: cambiar_contenido(
                                [
                                    equipos_view(page),
                                    usuarios_view(page),
                                    asignaciones_view(page),
                                    estadisticas_view(page),
                                ][e.control.selected_index]
                            ),
                        )
                    ),
                    content 
                ],
                expand=True
            )
        ]
    )