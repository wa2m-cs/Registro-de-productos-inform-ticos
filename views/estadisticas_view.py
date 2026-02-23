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
                ft.Text("Las estadísticas estarán disponimport mariadb
import matplotlib.pyplot as plt
import flet as ft
import os
import time

os.makedirs("assets/graficas", exist_ok=True)

def get_data(query):
    try:
        conn = mariadb.connect(
            host="localhost",
            user="root",
            password="",
            database="inventario_equipos"
        )
        cursor = conn.cursor()
        cursor.execute(query)
        data = cursor.fetchall()
        conn.close()
        return data
    except mariadb.Error as error:
        print(f"Error BD: {error}")
        return []

def equipos_por_estado():
    return get_data("""
        SELECT e.nombre_estado, COUNT(eq.id_equipo)
        FROM equipos eq
        JOIN estados e ON eq.id_estado = e.id_estado
        GROUP BY e.nombre_estado;
    """)

def equipos_por_tipo():
    return get_data("""
        SELECT t.nombre_tipo, COUNT(eq.id_equipo)
        FROM equipos eq
        JOIN tipo_equipo t ON eq.id_tipo = t.id_tipo
        GROUP BY t.nombre_tipo;
    """)

def asignaciones_por_mes():
    return get_data("""
        SELECT MONTH(fecha_asignacion), COUNT(*)
        FROM asignaciones
        GROUP BY MONTH(fecha_asignacion)
        ORDER BY 1;
    """)

def generar_grafico_barra(data, titulo, color):
    if not data:
        return None

    categorias, valores = zip(*data)
    plt.figure(figsize=(5, 3.5))
    plt.bar(categorias, valores, color=color, edgecolor="gray")
    plt.title(titulo)
    plt.ylabel("Cantidad")
    plt.tight_layout()

    ruta = f"assets/graficas/{titulo.replace(' ','_')}_{int(time.time())}.png"
    plt.savefig(ruta, transparent=True)
    plt.close()
    return ruta


def generar_grafico_linea(data, titulo, color):
    if not data:
        return None

    x, y = zip(*data)
    plt.figure(figsize=(6, 3.5))
    plt.plot(x, y, marker="o", color=color, linewidth=2)
    plt.title(titulo)
    plt.xlabel("Mes")
    plt.ylabel("Cantidad")
    plt.xticks(x)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()

    ruta = f"assets/graficas/{titulo.replace(' ','_')}_{int(time.time())}.png"
    plt.savefig(ruta, transparent=True)
    plt.close()
    return ruta

def estadisticas_view(page: ft.Page):

    slide_index = {"value": 0}

    tabla = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("Nombre")),
            ft.DataColumn(ft.Text("Tipo")),
            ft.DataColumn(ft.Text("Marca")),
            ft.DataColumn(ft.Text("Estado")),
            ft.DataColumn(ft.Text("Ubicación")),
        ],
        rows=[]
    )

    tabla_asignaciones = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("Equipo")),
            ft.DataColumn(ft.Text("Usuario")),
            ft.DataColumn(ft.Text("Fecha Asignación")),
        ],
        rows=[]
    )

    def cargar_tablas(e=None):

        tabla.rows.clear()
        data1 = get_data("""
            SELECT eq.nombre, t.nombre_tipo, m.nombre_marca,
                   es.nombre_estado, u.nombre_ubicacion
            FROM equipos eq
            JOIN tipo_equipo t ON eq.id_tipo = t.id_tipo
            JOIN marcas m ON eq.id_marca = m.id_marca
            JOIN estados es ON eq.id_estado = es.id_estado
            JOIN ubicaciones u ON eq.id_ubicacion = u.id_ubicacion;
        """)

        for row in data1:
            tabla.rows.append(
                ft.DataRow(cells=[ft.DataCell(ft.Text(str(c))) for c in row])
            )

        tabla_asignaciones.rows.clear()
        data2 = get_data("""
            SELECT eq.nombre, u.nombre,
                   a.fecha_asignacion
            FROM asignaciones a
            JOIN equipos eq ON a.id_equipo = eq.id_equipo
            JOIN usuarios u ON a.id_usuario = u.id_usuario;
        """)

        for row in data2:
            tabla_asignaciones.rows.append(
                ft.DataRow(cells=[ft.DataCell(ft.Text(str(c))) for c in row])
            )

        page.update()

    slide_container = ft.Container(expand=True)

    def update_slide():
        if slide_index["value"] == 0:
            slide_container.content = tabla
        else:
            slide_container.content = tabla_asignaciones
        page.update()

    def next_slide(e):
        slide_index["value"] = (slide_index["value"] + 1) % 2
        update_slide()

    def prev_slide(e):
        slide_index["value"] = (slide_index["value"] - 1) % 2
        update_slide()

    img_estado = ft.Image(src="", width=400, height=280, fit=ft.BoxFit.CONTAIN)
    img_tipo = ft.Image(src="", width=400, height=280, fit=ft.BoxFit.CONTAIN)
    img_asig = ft.Image(src="", width=500, height=280, fit=ft.BoxFit.CONTAIN)

    contenedor_graficos = ft.Column(spacing=20)

    def crear_card(titulo, img_control, color):
        return ft.Container(
            width=550,
            padding=15,
            content=ft.Row(
                [
                    ft.Container(
                        width=6,
                        height=320,
                        bgcolor=color,
                        border_radius=ft.border_radius.all(8),
                    ),
                    ft.Container(
                        expand=True,
                        padding=20,
                        bgcolor=ft.Colors.WHITE,
                        border_radius=ft.border_radius.all(12),
                        shadow=ft.BoxShadow(
                            blur_radius=12,
                            color=ft.Colors.with_opacity(0.15, ft.Colors.BLACK),
                            offset=ft.Offset(0, 4),
                        ),
                        content=ft.Column(
                            [
                                ft.Text(titulo, size=18, weight="bold"),
                                ft.Container(
                                    content=img_control,
                                    margin=ft.margin.only(top=15),
                                    alignment=ft.Alignment(0, 0),
                                ),
                            ]
                        ),
                    ),
                ]
            ),
        )

    def mostrar_estado(e):
        ruta = generar_grafico_barra(equipos_por_estado(), "Equipos por Estado", "#4A90E2")
        if ruta:
            img_estado.src = ruta
            contenedor_graficos.controls.clear()
            contenedor_graficos.controls.append(
                crear_card("Equipos por Estado", img_estado, "#4A90E2")
            )
            page.update()

    def mostrar_tipo(e):
        ruta = generar_grafico_barra(equipos_por_tipo(), "Equipos por Tipo", "#7ED321")
        if ruta:
            img_tipo.src = ruta
            contenedor_graficos.controls.clear()
            contenedor_graficos.controls.append(
                crear_card("Equipos por Tipo", img_tipo, "#7ED321")
            )
            page.update()

    def mostrar_asignaciones(e):
        ruta = generar_grafico_linea(asignaciones_por_mes(), "Asignaciones por Mes", "#F5A623")
        if ruta:
            img_asig.src = ruta
            contenedor_graficos.controls.clear()
            contenedor_graficos.controls.append(
                crear_card("Asignaciones por Mes", img_asig, "#F5A623")
            )
            page.update()

    cargar_tablas()
    update_slide()

    return ft.Container(
        expand=True,
        padding=30,
        content=ft.Column(
            [
                ft.Text("Estadísticas del Sistema", size=26, weight="bold"),

                ft.Container(height=20),

                ft.Row(
                    [
                        ft.IconButton(icon=ft.Icons.ARROW_BACK, on_click=prev_slide),
                        ft.Container(expand=True, content=slide_container),
                        ft.IconButton(icon=ft.Icons.ARROW_FORWARD, on_click=next_slide),
                    ]
                ),

                ft.Container(height=15),

                ft.Row(
                    [
                        ft.Container(expand=True),
                        ft.ElevatedButton("Actualizar Tablas", on_click=cargar_tablas),
                    ]
                ),

                ft.Container(height=30),

                ft.Row(
                    [
                        ft.ElevatedButton("Equipos por Estado", on_click=mostrar_estado),
                        ft.ElevatedButton("Equipos por Tipo", on_click=mostrar_tipo),
                        ft.ElevatedButton("Asignaciones por Mes", on_click=mostrar_asignaciones),
                    ],
                    spacing=20,
                ),

                ft.Container(height=30),

                contenedor_graficos,
            ],
            scroll=ft.ScrollMode.AUTO,
        ),
    )ibles pronto", size=20, weight="bold", color=ft.Colors.GREY_600),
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
