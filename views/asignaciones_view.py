import flet as ft
import mariadb
import re

def asignaciones_view(page: ft.Page):
    conn = page.db
    cursor = conn.cursor()
    
    equipo = ft.TextField(label="ID o Nombre del Equipo", expand=1, border_radius=8)
    usuario = ft.TextField(label="ID o Nombre del Usuario", expand=1, border_radius=8)
    fecha = ft.TextField(label="Fecha Asignación (YYYY-MM-DD)", expand=1, border_radius=8, icon=ft.Icons.CALENDAR_TODAY)
    mensaje = ft.Text("", weight=500)

    tabla = ft.DataTable(
        expand=True,
        columns=[
            ft.DataColumn(ft.Text("ID", weight="bold")),
            ft.DataColumn(ft.Text("Nombre de equipo", weight="bold")),
            ft.DataColumn(ft.Text("Nombre del empleado", weight="bold")), 
            ft.DataColumn(ft.Text("Fecha de la asignación", weight="bold")),
        ],
        rows=[] 
    )
    lista = ft.ListView([tabla], expand=True,scroll=ft.ScrollMode.AUTO)

    def asignar():
        try:
            
            if equipo.value == ""  or usuario.value == "" or fecha.value == "":
                mensaje.value = "No puede dejar los campos vacios."
            else:
                id_equipo = equipo.value
                id_usuario = usuario.value
                fecha_final = fecha.value
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fecha_final):
                    mensaje.value = "Formato inválido. Usa YYYY-MM-DD (ej: 2026-02-22)"
                    return

                if equipo.value.isdigit() == False:
                    sql = "SELECT id_equipo FROM equipos WHERE nombre = %s"
                    cursor.execute(sql, (equipo.value))
                    valores_equipo = cursor.fetchone()
                    
                    if valores_equipo is None:
                        mensaje.value = "Tiene que ser un nombre de equipo existente."
                        return
                    
                    id_equipo = valores_equipo[0]
                if usuario.value.isdigit() == False:
                    sql = "SELECT id_usuario FROM equipos WHERE nombre = %s"
                    cursor.execute(sql, (usuario.value))
                    valores_usuario = cursor.fetchone()

                    if valores_usuario is None:
                        mensaje.value = "Tiene que ser un nombre de usuario existente."
                        return
                    
                    id_usuario = valores_usuario[0]

                sqlfinal = "INSERT INTO asignaciones (id_equipo, id_usuario,fecha_asignacion) VALUES (%s, %s, %s)"
                cursor.execute(sqlfinal, (id_equipo, id_usuario, fecha_final))
                conn.commit()
                mensaje.value = "Asignación creada con éxito."
                usuario.value = ""
                fecha.value = ""
                equipo.value = ""
                page.update()

        except mariadb.Error as error:
            mensaje.value = f"Error al ejecutar la consulta: {error}"
            return

    form_card = ft.Card(
        elevation=2,
        content=ft.Container(
            padding=20,
            content=ft.Column([
                ft.Text("Nueva Asignación", size=18, weight="bold"),
                mensaje,
                ft.Row([equipo, usuario]),
                ft.Row([fecha, ft.Container(expand=1)]), 
                ft.Row([
                    ft.ElevatedButton("Asignar Equipo", icon=ft.Icons.ASSIGNMENT_TURNED_IN, bgcolor=ft.Colors.INDIGO, color=ft.Colors.WHITE, on_click=asignar),
                ], alignment=ft.MainAxisAlignment.END)
            ])
        )
    )
    try:
        tabla.rows.clear()

        sql = """
            SELECT 
                a.id_asignacion,
                e.nombre AS equipo_nombre,
                u.nombre AS usuario_nombre,
                a.fecha_asignacion
            FROM asignaciones a
            JOIN equipos e   ON e.id_equipo = a.id_equipo
            JOIN usuarios u  ON u.id_usuario = a.id_usuario
            ORDER BY a.id_asignacion DESC;
        """
        cursor.execute(sql)
        valores_asignaciones = cursor.fetchall()

        if not valores_asignaciones:
            lista.controls.append(ft.Text("No hay usuarios registrados."))
            page.update()
            return

        for (id_asignacion, equipo_nombre, usuario_nombre, fecha) in valores_asignaciones:
            tabla.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(id_asignacion))),
                        ft.DataCell(ft.Text(equipo_nombre)),
                        ft.DataCell(ft.Text(usuario_nombre)),
                        ft.DataCell(ft.Text(str(fecha)))
                    ]
                )
            )

        page.update()

    except mariadb.Error as error:
        mensaje.value = f"Error al ejecutar la consulta: {error}"
        page.update()
        return
    table_card = ft.Card(
        elevation=2,
        expand=True,
        content=ft.Container(
            padding=20,
            content=ft.Column([
                ft.Text("Listado de Asignaciones", size=18, weight="bold"),
                lista 
            ], expand=True)
        )
    )
    

    return ft.Column(
        [
            ft.Text("Asignaciones", size=25, weight="bold", color=ft.Colors.INDIGO_900),
            form_card,
            table_card
        ],
        expand=True
    )