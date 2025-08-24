import flet as ft
import generadorDeContraseña as gc


def main(page: ft.Page):
    # config page general
    page.title = "Generador de Claves"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window.maximizable = False
    page.window.width = 600
    page.window.height = 300
    page.window.min_width = 600
    page.window.min_height = 300
    page.window.max_width = 600
    page.window.max_height = 300
    page.window.top = 150
    page.window.left = 400
    page.theme_mode = ft.ThemeMode.DARK
    page.update()
    # --------------------------------------

    # Eventos
    def evento_generar(e):
        try:
            longitud = int(input_clave.value)
            resultado = gc.generador_de_claves(longitud)
            output_clave.value = resultado
            page.update()
        except:
            output_clave.value = "Error: Ingresa un número para la longitud."
            page.update()
    # --------------------------------------
    # Widgets
    titulo = ft.Text("Generar de Claves",
                     size=20,
                     weight=ft.FontWeight.BOLD)

    input_clave = ft.TextField(
        label="Ingrese la longitud de la clave",
        keyboard_type=ft.KeyboardType.NUMBER)

    boton = ft.ElevatedButton(text="Generar Clave",
                              on_click=evento_generar)

    output_clave = ft.TextField(label="Clave Generada",
                                value="",
                                read_only=True,
                                multiline=True,
                                min_lines=1,
                                max_lines=3)
    # --------------------------------------

    page.add(titulo, input_clave, boton, output_clave,)


ft.app(target=main)
