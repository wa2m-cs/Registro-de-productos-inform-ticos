import flet as ft
import mariadb


def main(page: ft.Page):
    try:
            connection = mariadb.connect(
                host="localhost",
                user="root",
                password="",
                database="inventario_equipos"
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

    usuarioLabel = ft.Text('Usuario', width=300)
    usuarioText = ft.TextField(width=300)
    contraseñaLabel = ft.Text('Contraseña', width=300)
    contraseñaText = ft.TextField(width=300, password=True)
    mensaje = ft.Text('', width=300, color="red")
    

    async def login(e):
        try:
              sql = "SELECT id_rol FROM usuarios WHERE correo = %s AND contrasena = %s"
              cursor.execute(sql, (usuarioText.value.strip(), contraseñaText.value))
              valores = cursor.fetchone()
              connection.commit()
              if valores:
                  mensaje.value = ""
                  page.update()
                  rol = valores[0]
                  await page.push_route('')
              else:
                  mensaje.value = "Usuario o contraseña incorrectos"
              
        except mariadb.Error as error:
              page.add(ft.Text(f"Error al ejecutar la consulta: {error}"))
              return
        
    loginButton = ft.Button('login', width=300, on_click=login)
    page.add(ft.Column(
         [
              titulo,
              usuarioLabel,
              usuarioText,
              contraseñaLabel,
              contraseñaText,
              loginButton,
              mensaje
         ],
         alignment=ft.MainAxisAlignment.CENTER,
         horizontal_alignment=ft.CrossAxisAlignment.CENTER
    ))
        


 
ft.run(main)
