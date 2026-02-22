import flet as ft

def login_view(page: ft.Page):

    async def login(e):
        usuario = usuario_txt.value
        contraseña = contraseña_txt.value

        # [BACKEND] Reemplazar este bloque con una petición a la BD para validar credenciales.
        if usuario == "admin" and contraseña == "123":
            page.rol = "admin"
            await page.push_route("/admin")

        elif usuario == "empleado" and contraseña == "123":
            page.rol = "empleado"
            await page.push_route("/empleado")

        else:
            mensaje.value = "Usuario o contraseña incorrectos"
            mensaje.color = ft.Colors.ERROR
            page.update()

    # --- UI Elements ---
    usuario_txt = ft.TextField(
        label="Usuario", 
        prefix_icon=ft.Icons.PERSON, 
        width=320, 
        border_radius=10
    )
    contraseña_txt = ft.TextField(
        label="Contraseña", 
        password=True, 
        can_reveal_password=True, 
        prefix_icon=ft.Icons.LOCK, 
        width=320, 
        border_radius=10
    )
    mensaje = ft.Text(weight="bold")

    login_card = ft.Card(
        elevation=10,
        content=ft.Container(
            padding=40,
            content=ft.Column(
                [
                    ft.Image(
                        src="logo.png",
                        width=100,  
                        height=100,
                        fit=ft.BoxFit.CONTAIN,
                    ),
                    ft.Text("Bienvenido", size=30, weight="bold", color=ft.Colors.INDIGO_900),
                    ft.Text("Inicia sesión para continuar", size=14, color=ft.Colors.GREY_600),
                    
                    ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
                    usuario_txt,
                    contraseña_txt,
                    ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
                    
                    ft.ElevatedButton(
                        "Iniciar sesión", 
                        on_click=login, 
                        width=320, 
                        height=45,
                        style=ft.ButtonStyle(
                            shape=ft.RoundedRectangleBorder(radius=10),
                            bgcolor=ft.Colors.INDIGO,
                            color=ft.Colors.WHITE
                        )
                    ),
                    mensaje
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        )
    )

    return ft.View(
        route="/",
        padding=0,
        controls=[
            ft.Container(
                expand=True,
                gradient=ft.LinearGradient(
                    begin=ft.Alignment.TOP_LEFT, 
                    end=ft.Alignment.BOTTOM_RIGHT,
                    colors=[ft.Colors.INDIGO_800, ft.Colors.BLUE_300]
                ),
                content=ft.Column(
                    [login_card],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                )
            )
        ],
    )