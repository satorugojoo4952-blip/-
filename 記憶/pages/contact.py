import flet as ft


class ContactPage:
    def __init__(self, app):
        self.app = app

    def build(self):
        return ft.Container(
            expand=True,
            bgcolor=ft.Colors.RED_600,
            content=ft.Column(
                expand=True,
                spacing=0,
                controls=[

                    # ── top bar with back button ──────────────────────────────
                    ft.Container(
                        height=60,
                        padding=ft.padding.symmetric(horizontal=8),
                        content=ft.Row(
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                # 44×44 touch target for back button
                                ft.Container(
                                    width=44, height=44,
                                    border_radius=22,
                                    alignment=ft.Alignment(0, 0),
                                    ink=True,
                                    on_click=lambda _: self.app.navigate_to("/login"),
                                    content=ft.Icon(ft.Icons.ARROW_BACK_IOS_NEW_ROUNDED, color=ft.Colors.WHITE, size=20),
                                ),
                                ft.Container(expand=True),
                                ft.Text("聯絡我們", color=ft.Colors.WHITE, size=18, weight=ft.FontWeight.W_600),
                                ft.Container(expand=True),
                                ft.Container(width=44),  # balance
                            ],
                        ),
                    ),

                    # ── scrollable body ───────────────────────────────────────
                    ft.Container(
                        expand=True,
                        content=ft.Column(
                            expand=True,
                            scroll=ft.ScrollMode.AUTO,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=0,
                            controls=[
                                ft.Container(height=16),

                                # brand icon
                                ft.Container(
                                    width=80, height=80,
                                    border_radius=40,
                                    bgcolor=ft.Colors.with_opacity(0.2, ft.Colors.WHITE),
                                    alignment=ft.Alignment(0, 0),
                                    content=ft.Icon(ft.Icons.FAVORITE, color=ft.Colors.WHITE, size=40),
                                ),
                                ft.Container(height=12),
                                ft.Text("我們在這裡幫助您", color=ft.Colors.WHITE70, size=14),
                                ft.Container(height=32),

                                # contact fields
                                ft.Container(
                                    margin=ft.margin.symmetric(horizontal=20),
                                    content=ft.Column(
                                        spacing=12,
                                        controls=[
                                            self._contact_row(ft.Icons.EMAIL_OUTLINED, "電子郵件", "jiahaokub@laolee.com"),
                                            self._contact_row(ft.Icons.CHAT_OUTLINED,  "WhatsApp", "+66555555555"),
                                            self._contact_row(ft.Icons.ACCESS_TIME_OUTLINED, "服務時間", "週一至週五 06:00–17:59"),
                                            self._contact_row(ft.Icons.PHONE_OUTLINED, "IG", "jiahao_thakoon"),
                                        ],
                                    ),
                                ),
                                ft.Container(height=48),

                                # call button — 56 dp tall, full-width feel
                                ft.Container(
                                    margin=ft.margin.symmetric(horizontal=20),
                                    content=ft.ElevatedButton(
                                        content=ft.Row(
                                            alignment=ft.MainAxisAlignment.CENTER,
                                            spacing=10,
                                            controls=[
                                                ft.Icon(ft.Icons.PHONE_IN_TALK_ROUNDED, color=ft.Colors.RED_600, size=22),
                                                ft.Text("立即撥打專線", color=ft.Colors.RED_600, size=16, weight=ft.FontWeight.W_600),
                                            ],
                                        ),
                                        bgcolor=ft.Colors.WHITE,
                                        width=float("inf"),
                                        height=56,
                                        style=ft.ButtonStyle(
                                            shape=ft.RoundedRectangleBorder(radius=16),
                                            elevation=0,
                                        ),
                                        on_click=self.make_call,
                                    ),
                                ),
                                ft.Container(height=40),
                            ],
                        ),
                    ),
                ],
            ),
        )

    def _contact_row(self, icon, label: str, value: str) -> ft.Container:
        return ft.Container(
            bgcolor=ft.Colors.with_opacity(0.18, ft.Colors.WHITE),
            border_radius=14,
            padding=ft.padding.symmetric(horizontal=16, vertical=16),
            content=ft.Row(
                spacing=14,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        width=40, height=40, border_radius=20,
                        bgcolor=ft.Colors.with_opacity(0.25, ft.Colors.WHITE),
                        alignment=ft.Alignment(0, 0),
                        content=ft.Icon(icon, color=ft.Colors.WHITE, size=20),
                    ),
                    ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text(label, color=ft.Colors.WHITE70, size=12),
                            ft.Text(value, color=ft.Colors.WHITE,   size=14, weight=ft.FontWeight.W_500),
                        ],
                    ),
                ],
            ),
        )

    def make_call(self, e):
        self.app.page.launch_url("tel:087887 555555555555555555555555+")