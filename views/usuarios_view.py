import flet as ft
import mariadb
import re

def usuarios_view(page: ft.Page):
    conn = page.db
    cursor = conn.cursor()

    nombre = ft.TextField(label="Nombre completo", expand=1, border_radius=8)
    correo = ft.TextField(label="Correo electrónico", expand=1, border_radius=8)
    contrasena = ft.TextField(label="Contraseña", expand=1, border_radius=8, password=True)
    mensaje = ft.Text("", weight=500)
    rol = ft.Dropdown(
        label="Rol del sistema",
        expand=1,
        border_radius=8,
        options=[
            ft.dropdown.Option("admin"),
            ft.dropdown.Option("empleado"),
        ]
    )

    tabla = ft.DataTable(
        expand=True,
        columns=[
            ft.DataColumn(ft.Text("ID", weight="bold")),
            ft.DataColumn(ft.Text("Nombre del usuario", weight="bold")),
            ft.DataColumn(ft.Text("Correo Electrónico", weight="bold")), 
            ft.DataColumn(ft.Text("Correo Electrónico", weight="bold"))
        ],
        rows=[] 
    )
    lista = ft.ListView([tabla], expand=True,scroll=ft.ScrollMode.AUTO)
    def registrarusuario(e):
        try:
            id_rolIns = 0
            if rol.value == "admin":
                id_rolIns = 1
            else:
                id_rolIns = 2

            if nombre.value == "" or correo.value == "" or contrasena.value == "" or rol.value == "":
                mensaje.value = "No puede dejar campos vacíos."
                page.update()
                return
            if not re.fullmatch(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$", correo.value):
                mensaje.value = "Correo inválido. Ej: usuario@gmail.com"
                mensaje.color = ft.Colors.ERROR
                page.update()
                return
            sql = "INSERT INTO usuarios (nombre, correo, contrasena, id_rol) VALUES (%s,%s,%s, %s)"
            cursor.execute(sql, (nombre.value, correo.value, contrasena.value, id_rolIns ))
            conn.commit()
            mensaje.value = "Usuario creado con éxito."
            nombre.value = contrasena.value = correo.value = rol.value = ""
            page.update()
            
        except mariadb.Error as error:
            mensaje.value = f"Error al ejecutar la consulta: {error}"
            page.update()
            return

    form_card = ft.Card(
        elevation=2,
        content=ft.Container(
            padding=20,
            content=ft.Column([
                ft.Text("Registrar Usuario", size=18, weight="bold"),
                mensaje,
                ft.Row([nombre, correo]),
                ft.Row([contrasena, rol]),
                ft.Row([
                    ft.ElevatedButton("Guardar", icon=ft.Icons.SAVE, bgcolor=ft.Colors.GREEN, color=ft.Colors.WHITE, on_click=registrarusuario),
                    ft.ElevatedButton("Actualizar", icon=ft.Icons.UPDATE, bgcolor=ft.Colors.BLUE, color=ft.Colors.WHITE),
                    ft.ElevatedButton("Eliminar", icon=ft.Icons.DELETE, bgcolor=ft.Colors.RED, color=ft.Colors.WHITE),
                ], alignment=ft.MainAxisAlignment.END),
            ])
        )
    )
    try:
        sql = "SELECT id_usuario, nombre, correo, id_rol correo FROM usuarios"
        cursor.execute(sql)
        valores_usuarios = cursor.fetchall()
        rol_txt = {1: "Administrador", 2: "Empleado"}
        for (id_usuario, nombre_, correo_, id_rol) in valores_usuarios:
            tabla.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(id_usuario)),
                        ft.DataCell(ft.Text(nombre_)),
                        ft.DataCell(ft.Text((correo_))),
                        ft.DataCell(ft.Text(rol_txt.get(id_rol, f"Rol {id_rol}")))
                    ]
                )
            )
        page.update()
    except mariadb.Error as error:
        mensaje.value = f"Error al ejecutar la consulta: {error}"
        return
    table_card = ft.Card(
        elevation=2,
        expand=True,
        content=ft.Container(
            padding=20,
            content=ft.Column([
                ft.Text("Listado de Usuarios", size=18, weight="bold"),
                lista 
            ], expand=True)
        )
    )

    return ft.Column(
        [
            ft.Text("Gestión de Usuarios", size=25, weight="bold", color=ft.Colors.INDIGO_900),
            form_card,
            table_card
        ],
        expand=True
    )