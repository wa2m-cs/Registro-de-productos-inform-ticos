import flet as ft
import mariadb
import re

def equipos_view(page: ft.Page):
    conn = page.db
    cursor = conn.cursor()
    def resolver_fk(cursor, tabla, col_id, col_nombre, valor):
        v = (valor or "").strip()
        if v.isdigit():
            return int(v)

        cursor.execute(f"SELECT {col_id} FROM {tabla} WHERE {col_nombre} = %s", (v,))
        row = cursor.fetchone()
        return row[0] if row else None


    def insertar_equipo(page, nombre, codigo, modelo, serie, fecha, tipo, marca, estado, ubicacion, mensaje, recargar=None):
        try:
            
            if not all([(nombre.value or "").strip(),
                        (codigo.value or "").strip(),
                        (modelo.value or "").strip(),
                        (serie.value or "").strip(),
                        (fecha.value or "").strip(),
                        (tipo.value or "").strip(),
                        (marca.value or "").strip(),
                        (estado.value or "").strip(),
                        (ubicacion.value or "").strip()]):
                mensaje.value = "No podés dejar campos vacíos."
                mensaje.color = ft.Colors.ERROR
                page.update()
                return

            fecha_txt = fecha.value.strip()
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fecha_txt):
                mensaje.value = "Formato de fecha inválido. Usa YYYY-MM-DD (ej: 2026-02-22)"
                mensaje.color = ft.Colors.ERROR
                page.update()
                return


            id_tipo = resolver_fk(cursor, "tipo_equipo", "id_tipo", "nombre_tipo", tipo.value)
            if id_tipo is None:
                cursor.close()
                mensaje.value = "Tipo de equipo no existe (poné un nombre válido o ID)."
                mensaje.color = ft.Colors.ERROR
                page.update()
                return

            id_marca = resolver_fk(cursor, "marcas", "id_marca", "nombre_marca", marca.value)
            if id_marca is None:
                cursor.close()
                mensaje.value = "Marca no existe (poné un nombre válido o ID)."
                mensaje.color = ft.Colors.ERROR
                page.update()
                return

            id_estado = resolver_fk(cursor, "estados", "id_estado", "nombre_estado", estado.value)
            if id_estado is None:
                cursor.close()
                mensaje.value = "Estado no existe (poné un nombre válido o ID)."
                mensaje.color = ft.Colors.ERROR
                page.update()
                return

            id_ubicacion = resolver_fk(cursor, "ubicaciones", "id_ubicacion", "nombre_ubicacion", ubicacion.value)
            if id_ubicacion is None:
                cursor.close()
                mensaje.value = "Ubicación no existe (poné un nombre válido o ID)."
                mensaje.color = ft.Colors.ERROR
                page.update()
                return

            sql = """
                INSERT INTO equipos
                (nombre, codigo_inventario, modelo, numero_serie, fecha_compra, id_tipo, id_marca, id_estado, id_ubicacion)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(sql, (
                nombre.value.strip(),
                codigo.value.strip(),
                modelo.value.strip(),
                serie.value.strip(),
                fecha_txt,
                id_tipo, id_marca, id_estado, id_ubicacion
            ))
            conn.commit()

            mensaje.value = "Equipo agregado con éxito."
            mensaje.color = ft.Colors.GREEN

            nombre.value = codigo.value = modelo.value = serie.value = fecha.value = ""
            tipo.value = marca.value = estado.value = ubicacion.value = ""

            page.update()

        except mariadb.Error as err:
            mensaje.value = f"Error BD: {err}"
            mensaje.color = ft.Colors.ERROR
            page.update()

    nombre = ft.TextField(label="Nombre", expand=True, border_radius=8)
    codigo = ft.TextField(label="Código Inventario", expand=True, border_radius=8)
    modelo = ft.TextField(label="Modelo", expand=True, border_radius=8)
    serie = ft.TextField(label="Número Serie", expand=True, border_radius=8)
    fecha = ft.TextField(label="Fecha de compra", expand=True, border_radius=8)
    tipo = ft.TextField(label="Tipo de equipo", expand=True, border_radius=8)
    marca = ft.TextField(label="Marca", expand=True, border_radius=8)
    estado = ft.TextField(label="Estado", expand=True, border_radius=8)
    ubicacion = ft.TextField(label="Ubicación", expand=True, border_radius=8)

    mensaje = ft.Text("", weight=500)

    tabla = ft.DataTable(
        expand=True,
        columns=[
            ft.DataColumn(ft.Text("ID", weight="bold")),
            ft.DataColumn(ft.Text("Nombre", weight="bold")),
            ft.DataColumn(ft.Text("Código", weight="bold")),
            ft.DataColumn(ft.Text("Modelo", weight="bold")),
            ft.DataColumn(ft.Text("Serie", weight="bold")), 
        ],
        rows=[] 
    )
    lista = ft.ListView([tabla], expand=True,scroll=ft.ScrollMode.AUTO)

    form_card = ft.Card(
        elevation=2,
        content=ft.Container(
            padding=20,
            content=ft.Column([
                ft.Text("Registrar Nuevo Equipo", size=18, weight="bold"),
                mensaje,
                ft.Row([nombre, codigo, modelo]),
                ft.Row([serie, fecha, tipo]),
                ft.Row([marca, estado, ubicacion]),
                ft.Row([
                    ft.ElevatedButton("Guardar", icon=ft.Icons.SAVE, bgcolor=ft.Colors.GREEN, color=ft.Colors.WHITE, on_click=lambda e: insertar_equipo(
        page, nombre, codigo, modelo, serie, fecha, tipo, marca, estado, ubicacion, mensaje)),
                    ft.ElevatedButton("Actualizar", icon=ft.Icons.UPDATE, bgcolor=ft.Colors.BLUE, color=ft.Colors.WHITE),
                    ft.ElevatedButton("Eliminar", icon=ft.Icons.DELETE, bgcolor=ft.Colors.RED, color=ft.Colors.WHITE),
                ], alignment=ft.MainAxisAlignment.END),
            ])
        )
    )
    try:
        tabla.rows.clear()
        sql = "SELECT id_equipo, nombre, codigo_inventario, modelo, numero_serie FROM equipos;"
        cursor.execute(sql)
        valores_equipos = cursor.fetchall()
        if not valores_equipos:
            lista.controls.append(ft.Text("No hay equipos registrados."))
            page.update()
            return
        for (id_equipo, nombre_, codigo_, modelo_, serie_) in valores_equipos:
            tabla.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(id_equipo)),
                        ft.DataCell(ft.Text(nombre_)),
                        ft.DataCell(ft.Text(str(codigo_))),
                        ft.DataCell(ft.Text(modelo_)),
                        ft.DataCell(ft.Text(serie_)), 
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
                ft.Text("Listado de Equipos", size=18, weight="bold"),
                lista 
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