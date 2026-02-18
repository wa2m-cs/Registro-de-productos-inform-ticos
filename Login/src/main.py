import flet as ft
import mariadb


def main(page: ft.Page):
    try:
            connection = mariadb.connect(
                host="localhost",
                user="root",
                password="",
                database="Inventaeriodb"
            )
            cursor = connection.cursor()

    except mariadb.Error as error:
        page.add(ft.Text(f"Error al conectar a la base de datos: {error}"))
        return

    page.title = "login"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    page.window.width = 400
    page.window.height = 400

    titulo = ft.Text(
         'Inicio de Sesión',
         color='Black',
         size=30,
         weight='bold',
         font_family='Impact',
         text_align='center'
    )

    usuarioLabel = ft.Text(label="Usuario", width=300)
    usuarioText = ft.TextField(width=300)
    contraseñaLabel = ft.Text(label="Contraseña", width=300)
    contraseñaText = ft.TextField(width=300, password=True)
    loginButton = ft.Button(text="Login", width=300, on_click=lambda e: login(usuarioText.value, contraseñaText.value))

    def login(usuarioText, contraseñaText):
        try:
              sql = f"""
              SELECT rol FROM usuarios WHERE usuario = '{usuarioText}' AND contraseña = '{contraseñaText}'
              """
              cursor.execute(sql)
              valores = cursor.fetchone()
              if valores:
                  rol = valores[0]
                  page.go(f"/menu.py")
              else:
                  page.add(ft.Text("Usuario o contraseña incorrectos", color="red"))
              
        except mariadb.Error as error:
              page.add(ft.Text(f"Error al ejecutar la consulta: {error}"))
              return
         
        


 
ft.run(main)
