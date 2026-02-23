import flet as ft


# ── Design tokens ─────────────────────────────────────────────────────────────
_PRIMARY   = ft.Colors.RED_500
_BG        = ft.Colors.GREY_50
_CARD      = ft.Colors.WHITE
_TEXT_DARK = ft.Colors.GREY_900
_TEXT_MID  = ft.Colors.GREY_600
_TEXT_HINT = ft.Colors.GREY_400
_RADIUS    = 14
_BTN_H     = 52   # 52 dp — comfortable touch target (≥ 48 dp)


class LoginPage:
    def __init__(self, app):
        self.app = app

        # ── inline error labels ───────────────────────────────────────────────
        self.acc_error = ft.Text("", color=ft.Colors.RED_600, size=12, visible=False)
        self.pwd_error = ft.Text("", color=ft.Colors.RED_600, size=12, visible=False)

        # ── input fields ──────────────────────────────────────────────────────
        self.acc_input = ft.TextField(
            label="手機號碼／電子郵件",
            border_radius=_RADIUS,
            prefix_icon=ft.Icons.PERSON_OUTLINE,
            keyboard_type=ft.KeyboardType.EMAIL,
            on_change=lambda _: self._clear_error("acc"),
            text_size=15,
            height=56,                  # tall enough for thumb input
            content_padding=ft.padding.symmetric(horizontal=16, vertical=14),
        )
        self.pwd_input = ft.TextField(
            label="密碼",
            password=True,
            can_reveal_password=True,
            border_radius=_RADIUS,
            prefix_icon=ft.Icons.LOCK_OUTLINE,
            on_change=lambda _: self._clear_error("pwd"),
            text_size=15,
            height=56,
            content_padding=ft.padding.symmetric(horizontal=16, vertical=14),
        )

    # ── helpers ───────────────────────────────────────────────────────────────
    def _show_error(self, field: str, message: str):
        if field == "acc":
            self.acc_input.border_color = ft.Colors.RED_600
            self.acc_error.value = message
            self.acc_error.visible = True
        elif field == "pwd":
            self.pwd_input.border_color = ft.Colors.RED_600
            self.pwd_error.value = message
            self.pwd_error.visible = True

    def _clear_error(self, field: str):
        if field == "acc":
            self.acc_input.border_color = None
            self.acc_error.value = ""
            self.acc_error.visible = False
        elif field == "pwd":
            self.pwd_input.border_color = None
            self.pwd_error.value = ""
            self.pwd_error.visible = False
        try:
            self.app.page.update()
        except Exception:
            pass

    # ── build ─────────────────────────────────────────────────────────────────
    def build(self):
        return ft.Container(
            expand=True,
            bgcolor=_BG,
            # SafeArea-like top padding so content clears the status bar
            padding=ft.padding.only(top=0),
            content=ft.Column(
                expand=True,
                scroll=ft.ScrollMode.AUTO,       # keyboard pushes content up
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[

                    # ── hero / branding area ──────────────────────────────────
                    ft.Container(
                        padding=ft.padding.only(top=72, bottom=28),
                        alignment=ft.Alignment(0, 0),
                        content=ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=6,
                            controls=[
                                # icon badge
                                ft.Container(
                                    width=80, height=80, border_radius=40,
                                    bgcolor=_PRIMARY,
                                    alignment=ft.Alignment(0, 0),
                                    shadow=ft.BoxShadow(
                                        blur_radius=24,
                                        color=ft.Colors.with_opacity(0.28, _PRIMARY),
                                        offset=ft.Offset(0, 8),
                                    ),
                                    content=ft.Icon(ft.Icons.FAVORITE, color=ft.Colors.WHITE, size=38),
                                ),
                                ft.Container(height=14),
                                ft.Text(
                                    "記憶",
                                    size=28,
                                    weight=ft.FontWeight.BOLD,
                                    color=_TEXT_DARK,
                                    text_align=ft.TextAlign.CENTER,
                                ),
                                ft.Text(
                                    "記憶助手・您的貼心照護夥伴",
                                    size=14,
                                    color=_TEXT_HINT,
                                    text_align=ft.TextAlign.CENTER,
                                ),
                            ],
                        ),
                    ),

                    # ── login card ────────────────────────────────────────────
                    ft.Container(
                        # 16 dp side margins → full-width feel on 390 dp screen
                        margin=ft.margin.symmetric(horizontal=16),
                        padding=ft.padding.symmetric(horizontal=20, vertical=24),
                        bgcolor=_CARD,
                        border_radius=20,
                        shadow=ft.BoxShadow(
                            spread_radius=0, blur_radius=24,
                            color=ft.Colors.with_opacity(0.09, ft.Colors.BLACK),
                            offset=ft.Offset(0, 6),
                        ),
                        content=ft.Column(
                            spacing=0,
                            controls=[

                                ft.Text("歡迎你", size=18, weight=ft.FontWeight.W_600, color=_TEXT_DARK),
                                ft.Text("請登入您的帳號", size=13, color=_TEXT_MID),
                                ft.Container(height=20),

                                # account field
                                self.acc_input,
                                ft.Container(
                                    content=self.acc_error,
                                    padding=ft.padding.only(left=4, top=4),
                                ),
                                ft.Container(height=12),

                                # password field
                                self.pwd_input,
                                ft.Container(
                                    content=self.pwd_error,
                                    padding=ft.padding.only(left=4, top=4),
                                ),
                                ft.Container(height=24),

                                # login button — full-width, 52 dp tall
                                ft.ElevatedButton(
                                    content=ft.Row(
                                        [
                                            ft.Icon(ft.Icons.LOGIN_ROUNDED, size=20, color=ft.Colors.WHITE),
                                            ft.Text("登入", color=ft.Colors.WHITE, size=16, weight=ft.FontWeight.W_600),
                                        ],
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        spacing=8,
                                    ),
                                    bgcolor=_PRIMARY,
                                    width=float("inf"),
                                    height=_BTN_H,
                                    style=ft.ButtonStyle(
                                        shape=ft.RoundedRectangleBorder(radius=_RADIUS),
                                        elevation=0,
                                        shadow_color=ft.Colors.with_opacity(0.3, _PRIMARY),
                                    ),
                                    on_click=self.handle_login,
                                ),
                                ft.Container(height=16),

                                # contact link
                                ft.Row(
                                    [
                                        ft.Text("需要協助？", size=13, color=_TEXT_MID),
                                        ft.TextButton(
                                            "聯絡我們",
                                            style=ft.ButtonStyle(
                                                color=_PRIMARY,
                                                padding=ft.padding.symmetric(horizontal=4),
                                            ),
                                            on_click=lambda _: self.app.page.go("/contact"),
                                        ),
                                    ],
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    spacing=0,
                                ),
                            ],
                        ),
                    ),

                    # bottom breathing room
                    ft.Container(height=40),
                ],
            ),
        )

    # ── event handler ─────────────────────────────────────────────────────────
    async def handle_login(self, e):
        acc = (self.acc_input.value or "").strip()
        pwd = (self.pwd_input.value or "").strip()

        self._clear_error("acc")
        self._clear_error("pwd")

        has_error = False
        if not acc:
            self._show_error("acc", "⚠ 請輸入手機號碼或電子郵件")
            has_error = True
        if not pwd:
            self._show_error("pwd", "⚠ 請輸入密碼")
            has_error = True

        if has_error:
            self.app.page.update()
            return

        self.app.navigate_to("/home")