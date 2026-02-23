import flet as ft
from app import AppMain


async def main(page: ft.Page):
    page.title = "CareConnect"

    # ── Mobile window (iPhone 390×844) ────────────────────────────────────────
    page.window.width = 390
    page.window.height = 844
    page.window.resizable = False

    # ── Global page settings ──────────────────────────────────────────────────
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 0
    page.spacing = 0
    page.bgcolor = ft.Colors.GREY_100
    page.theme = ft.Theme(
        color_scheme_seed=ft.Colors.RED_500,
        visual_density=ft.VisualDensity.COMFORTABLE,
    )

    app = AppMain(page)
    app.run()

ft.app(target=main, view=ft.AppView.WEB_BROWSER)