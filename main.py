import flet as ft
from login import login_view
from views.admin_view import admin_view
from views.empleado_view import empleado_view
import mariadb

async def main(page: ft.Page):
    page.title = "Sistema de Control de Inventario"
    page.window.maximized = True 
    page.theme_mode = ft.ThemeMode.LIGHT
    page.theme = ft.Theme(color_scheme_seed=ft.Colors.INDIGO)

    page.rol = None
    try:
            page.db = mariadb.connect(
                host="localhost",
                user="root",
                password="",
                database="inventario_equipos"
            )
    except mariadb.Error as err:
            page.add(ft.Text(f"Error al conectar a la base de datos: {err}"))
            return

    def on_disconnect(e):
        try:
            page.db.close()
        except:
            pass

    page.on_disconnect = on_disconnect

    async def route_change(e):
        page.views.clear()

        if page.route == "/":
            page.views.append(login_view(page))

        elif page.route == "/admin":
            page.views.append(admin_view(page))

        elif page.route == "/empleado":
            page.views.append(empleado_view(page))

        page.update()

    page.on_route_change = route_change

    page.route = "/"
    await route_change(None)

ft.app(target=main, assets_dir="img")