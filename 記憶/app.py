import flet as ft
from pages.login import LoginPage
from pages.home import HomePage
from pages.contact import ContactPage


class AppMain:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.on_route_change = self.route_change

        self.container = ft.Container(
            expand=True,
            bgcolor=ft.Colors.WHITE,
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
        )
        self.page.add(self.container)

    async def route_change(self, e):
        self.container.content = None

        if self.page.route == "/home":
            view = HomePage(self)
        elif self.page.route == "/contact":
            view = ContactPage(self)
        else:
            view = LoginPage(self)

        self.container.content = view.build()
        self.page.update()

    def navigate_to(self, route_name):
        self.page.go(route_name)

    def run(self):
        self.page.go("/login")