import flet as ft

# ── Design tokens ─────────────────────────────────────────────────────────────
_PRIMARY    = ft.Colors.RED_600
_YELLOW     = ft.Colors.YELLOW_600
_GREEN      = ft.Colors.GREEN_600
_BG         = ft.Colors.GREY_100
_CARD       = ft.Colors.WHITE
_TEXT_DARK  = ft.Colors.GREY_900
_TEXT_MID   = ft.Colors.GREY_600
_NAVBAR_H   = 68    # bottom nav height in dp
_TOPBAR_H   = 60    # top bar height in dp
_H_PAD      = 12    # horizontal page margin

class HomePage:
    def __init__(self, app):
        self.app = app
        self.search_value = ""
        self.task_done = False
        self.routine_done = 2

    # ── reusable card shell ───────────────────────────────────────────────────
    def _card(self, content, margin_h=_H_PAD, extra_margin=None) -> ft.Container:
        return ft.Container(
            margin=extra_margin or ft.margin.symmetric(horizontal=margin_h),
            bgcolor=_CARD,
            border_radius=14,
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
            shadow=ft.BoxShadow(
                blur_radius=8,
                color=ft.Colors.with_opacity(0.06, ft.Colors.BLACK),
                offset=ft.Offset(0, 2),
            ),
            content=content,
        )

    def _card_header(self, label: str, bg_color, text_color=ft.Colors.WHITE) -> ft.Container:
        return ft.Container(
            content=ft.Text(label, size=15, weight=ft.FontWeight.BOLD, color=text_color),
            bgcolor=bg_color,
            padding=ft.padding.symmetric(vertical=11),
            width=float("inf"),
            alignment=ft.Alignment(0, 0),
        )

    def _mark_done_btn(self) -> ft.OutlinedButton:
        return ft.OutlinedButton(
            content=ft.Text("標記為已完成", color=ft.Colors.BLUE_700, size=13),
            style=ft.ButtonStyle(
                side=ft.BorderSide(1.5, ft.Colors.BLUE_300),
                shape=ft.RoundedRectangleBorder(radius=8),
                padding=ft.padding.symmetric(horizontal=24, vertical=10),
            ),
            on_click=self.handle_mark_done,
        )

    # ── build ─────────────────────────────────────────────────────────────────
    def build(self):
        return ft.Column(
            expand=True,
            spacing=0,
            controls=[

                # ── STATUS BAR SPACER (mimics iOS/Android safe area) ──────────
                ft.Container(height=0, bgcolor=_CARD),

                # ══════════════════════════════════════════════════════════════
                # TOP BAR
                # ══════════════════════════════════════════════════════════════
                ft.Container(
                    height=_TOPBAR_H,
                    bgcolor=_CARD,
                    padding=ft.padding.symmetric(horizontal=16),
                    shadow=ft.BoxShadow(
                        blur_radius=6,
                        color=ft.Colors.with_opacity(0.07, ft.Colors.BLACK),
                        offset=ft.Offset(0, 2),
                    ),
                    content=ft.Row(
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            # avatar
                            ft.Container(
                                width=40, height=40, border_radius=20,
                                bgcolor=ft.Colors.BLUE_GREY_300,
                                alignment=ft.Alignment(0, 0),
                                content=ft.Stack([
                                    ft.Container(
                                        alignment=ft.Alignment(0, 0),
                                        content=ft.Icon(ft.Icons.PERSON_OUTLINE, color=ft.Colors.WHITE, size=22),
                                    ),
                                    ft.Container(
                                        alignment=ft.Alignment(0.8, 0.8),
                                        content=ft.Container(
                                            width=14, height=14, border_radius=7,
                                            bgcolor=ft.Colors.GREEN_400,
                                            alignment=ft.Alignment(0, 0),
                                            content=ft.Icon(ft.Icons.CHAT_BUBBLE_OUTLINE, size=8, color=ft.Colors.WHITE),
                                        ),
                                    ),
                                ]),
                            ),
                            # greeting
                            ft.Column(
                                expand=True,
                                spacing=1,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Text("歡迎您記憶助手，請選擇", size=13, weight=ft.FontWeight.W_600, color=_TEXT_DARK, text_align=ft.TextAlign.CENTER),
                                    ft.Text("你想紀錄的事情", size=13, weight=ft.FontWeight.W_600, color=_TEXT_DARK, text_align=ft.TextAlign.CENTER),
                                ],
                            ),
                            # notification bell (44×44 touch target)
                            ft.Container(
                                width=44, height=44,
                                    border_radius=22,
                                    alignment=ft.Alignment(0, 0),
                                    ink=True,
                                    on_click=lambda _: self.app.navigate_to("/login"),
                                    content=ft.Icon(ft.Icons.ARROW_BACK_IOS_NEW_ROUNDED, color=ft.Colors.WHITE, size=20)
                            ),
                        ],
                    ),
                ),

                # ══════════════════════════════════════════════════════════════
                # SCROLLABLE BODY
                # ══════════════════════════════════════════════════════════════
                ft.Container(
                    expand=True,
                    bgcolor=_BG,
                    content=ft.Column(
                        scroll=ft.ScrollMode.AUTO,
                        spacing=10,
                        controls=[
                            ft.Container(height=10),

                            # ── SEARCH BAR ────────────────────────────────────
                            ft.Container(
                                margin=ft.margin.symmetric(horizontal=_H_PAD),
                                height=46,
                                content=ft.TextField(
                                    hint_text="搜尋",
                                    hint_style=ft.TextStyle(color=ft.Colors.GREY_400),
                                    prefix_icon=ft.Icons.SEARCH,
                                    border_radius=23,
                                    bgcolor=_CARD,
                                    border_color=ft.Colors.TRANSPARENT,
                                    focused_border_color=_PRIMARY,
                                    text_size=14,
                                    content_padding=ft.padding.symmetric(vertical=10, horizontal=8),
                                    on_change=self.handle_search,
                                ),
                            ),

                            # ── HIGH PRIORITY CARD ────────────────────────────
                            self._card(
                                content=ft.Column(
                                    spacing=0,
                                    controls=[
                                        self._card_header("高優先順序", _PRIMARY),
                                        ft.Container(
                                            padding=ft.padding.symmetric(horizontal=16, vertical=14),
                                            content=ft.Column(
                                                spacing=10,
                                                controls=[
                                                    ft.Row(
                                                        spacing=8,
                                                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                                        controls=[
                                                            ft.Container(
                                                                width=32, height=32,
                                                                border_radius=16,
                                                                bgcolor=ft.Colors.RED_50,
                                                                alignment=ft.Alignment(0, 0),
                                                                content=ft.Icon(ft.Icons.MEDICATION_OUTLINED, size=18, color=_PRIMARY),
                                                            ),
                                                            ft.Column(
                                                                spacing=1,
                                                                expand=True,
                                                                controls=[
                                                                    ft.Text("午餐後服樂", size=14, weight=ft.FontWeight.W_600, color=_TEXT_DARK),
                                                                    ft.Row(
                                                                        spacing=4,
                                                                        controls=[
                                                                            ft.Icon(ft.Icons.ACCESS_TIME_OUTLINED, size=13, color=_TEXT_MID),
                                                                            ft.Text("下午 1：30", size=12, color=_TEXT_MID),
                                                                        ],
                                                                    ),
                                                                ],
                                                            ),
                                                        ],
                                                    ),
                                                    ft.Container(
                                                        content=self._mark_done_btn(),
                                                        alignment=ft.Alignment(0, 0),
                                                    ),
                                                ],
                                            ),
                                        ),
                                    ],
                                ),
                            ),

                            # ── ROUTINE CARD ──────────────────────────────────
                            self._card(
                                content=ft.Column(
                                    spacing=0,
                                    controls=[
                                        self._card_header("例行公事", ft.Colors.YELLOW_600, ft.Colors.GREY_900),
                                        ft.Container(
                                            padding=ft.padding.symmetric(horizontal=16, vertical=14),
                                            content=ft.Column(
                                                spacing=8,
                                                controls=[
                                                    # progress bar
                                                    ft.Container(
                                                        border_radius=6,
                                                        clip_behavior=ft.ClipBehavior.HARD_EDGE,
                                                        content=ft.ProgressBar(
                                                            value=self.routine_done / 3,
                                                            bgcolor=ft.Colors.GREY_200,
                                                            color=ft.Colors.GREY_800,
                                                            height=12,
                                                        ),
                                                    ),
                                                    ft.Row(
                                                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                                        controls=[
                                                            ft.Text("今日已完成", size=13, color=_TEXT_MID),
                                                            ft.Text(
                                                                f"{self.routine_done} / 3",
                                                                size=13,
                                                                weight=ft.FontWeight.W_600,
                                                                color=_TEXT_DARK,
                                                            ),
                                                        ],
                                                    ),
                                                ],
                                            ),
                                        ),
                                    ],
                                ),
                            ),

                            # ── BOTTOM ROW: context reminder + memory vault ────
                            ft.Container(
                                margin=ft.margin.symmetric(horizontal=_H_PAD),
                                content=ft.Row(
                                    spacing=10,
                                    vertical_alignment=ft.CrossAxisAlignment.STRETCH,
                                    controls=[

                                        # ── context reminder ──────────────────
                                        ft.Container(
                                            expand=True,
                                            bgcolor=_CARD,
                                            border_radius=14,
                                            shadow=ft.BoxShadow(
                                                blur_radius=8,
                                                color=ft.Colors.with_opacity(0.06, ft.Colors.BLACK),
                                                offset=ft.Offset(0, 2),
                                            ),
                                            padding=ft.padding.all(14),
                                            content=ft.Column(
                                                spacing=8,
                                                controls=[
                                                    ft.Text("情境式提醒", size=13, weight=ft.FontWeight.W_600, color=_TEXT_DARK),
                                                    ft.Container(
                                                        width=52, height=52,
                                                        border_radius=10,
                                                        bgcolor=ft.Colors.BLUE_50,
                                                        alignment=ft.Alignment(0, 0),
                                                        content=ft.Icon(ft.Icons.MAP_OUTLINED, size=28, color=_PRIMARY),
                                                    ),
                                                    ft.Row(
                                                        spacing=4,
                                                        controls=[
                                                            ft.Icon(ft.Icons.ACCESS_TIME_OUTLINED, size=13, color=_TEXT_MID),
                                                            ft.Text("12：30", size=12, color=_TEXT_MID),
                                                        ],
                                                    ),
                                                    ft.Text("起市買菜", size=13, color=_TEXT_DARK, weight=ft.FontWeight.W_500),
                                                ],
                                            ),
                                        ),

                                        # ── memory vault ──────────────────────
                                        ft.Container(
                                            expand=True,
                                            height=160,
                                            border_radius=14,
                                            clip_behavior=ft.ClipBehavior.HARD_EDGE,
                                            shadow=ft.BoxShadow(
                                                blur_radius=8,
                                                color=ft.Colors.with_opacity(0.06, ft.Colors.BLACK),
                                                offset=ft.Offset(0, 2),
                                            ),
                                            content=ft.Stack(
                                                expand=True,
                                                controls=[
                                                    # map-style tiled background
                                                    ft.Container(
                                                        expand=True,
                                                        bgcolor=ft.Colors.LIGHT_GREEN_100,
                                                        content=ft.Column(
                                                            alignment=ft.MainAxisAlignment.SPACE_EVENLY,
                                                            spacing=2,
                                                            controls=[
                                                                ft.Row(spacing=2, controls=[
                                                                    ft.Container(expand=True, height=36, bgcolor=ft.Colors.LIGHT_GREEN_200, border_radius=3),
                                                                    ft.Container(expand=2, height=36, bgcolor=ft.Colors.LIGHT_GREEN_300, border_radius=3),
                                                                ]),
                                                                ft.Row(spacing=2, controls=[
                                                                    ft.Container(expand=2, height=28, bgcolor=ft.Colors.LIGHT_GREEN_300, border_radius=3),
                                                                    ft.Container(expand=True, height=28, bgcolor=ft.Colors.LIGHT_GREEN_200, border_radius=3),
                                                                ]),
                                                                ft.Row(spacing=2, controls=[
                                                                    ft.Container(expand=True, height=32, bgcolor=ft.Colors.LIGHT_GREEN_200, border_radius=3),
                                                                    ft.Container(expand=True, height=32, bgcolor=ft.Colors.LIGHT_GREEN_100, border_radius=3),
                                                                    ft.Container(expand=True, height=32, bgcolor=ft.Colors.LIGHT_GREEN_300, border_radius=3),
                                                                ]),
                                                            ],
                                                        ),
                                                    ),
                                                    # location pin
                                                    ft.Container(
                                                        alignment=ft.Alignment(0.2, -0.4),
                                                        content=ft.Icon(ft.Icons.LOCATION_PIN, size=36, color=_PRIMARY),
                                                    ),
                                                    # vault button
                                                    ft.Container(
                                                        alignment=ft.Alignment(0, 0.85),
                                                        content=ft.ElevatedButton(
                                                            content=ft.Text(
                                                                "記憶保險庫",
                                                                color=ft.Colors.WHITE,
                                                                size=13,
                                                                weight=ft.FontWeight.W_600,
                                                            ),
                                                            bgcolor=_GREEN,
                                                            style=ft.ButtonStyle(
                                                                shape=ft.RoundedRectangleBorder(radius=10),
                                                                elevation=2,
                                                                padding=ft.padding.symmetric(horizontal=14, vertical=8),
                                                            ),
                                                            on_click=lambda _: None,
                                                        ),
                                                    ),
                                                ],
                                            ),
                                        ),
                                    ],
                                ),
                            ),

                            # bottom breathing room above nav bar
                            ft.Container(height=12),
                        ],
                    ),
                ),

                # ══════════════════════════════════════════════════════════════
                # BOTTOM NAVIGATION BAR
                # ══════════════════════════════════════════════════════════════
                ft.Container(
                    height=_NAVBAR_H,
                    bgcolor=_CARD,
                    shadow=ft.BoxShadow(
                        blur_radius=12,
                        color=ft.Colors.with_opacity(0.10, ft.Colors.BLACK),
                        offset=ft.Offset(0, -2),
                    ),
                    content=ft.NavigationBar(
                        destinations=[
                            ft.NavigationBarDestination(icon=ft.Icons.HOME_OUTLINED,    selected_icon=ft.Icons.HOME_FILLED,            label="首頁"),
                            ft.NavigationBarDestination(icon=ft.Icons.SCHEDULE_OUTLINED, selected_icon=ft.Icons.SCHEDULE,              label="時間"),
                            ft.NavigationBarDestination(icon=ft.Icons.BAR_CHART_OUTLINED, selected_icon=ft.Icons.BAR_CHART,            label="統計"),
                            ft.NavigationBarDestination(icon=ft.Icons.SETTINGS_OUTLINED,  selected_icon=ft.Icons.SETTINGS,             label="設定"),
                        ],
                        selected_index=0,
                        bgcolor=_CARD,
                        indicator_color=ft.Colors.RED_50,
                        label_behavior=ft.NavigationBarLabelBehavior.ALWAYS_SHOW,
                        on_change=self.handle_nav_change,
                    ),
                ),
            ],
        )

    # ── event handlers ────────────────────────────────────────────────────────
    def handle_search(self, e):
        self.search_value = e.control.value

    def handle_mark_done(self, e):
        self.task_done = not self.task_done
        btn = e.control
        btn.content.value  = "已完成 ✓" if self.task_done else "標記為已完成"
        btn.content.color  = ft.Colors.GREEN_700 if self.task_done else ft.Colors.BLUE_700
        btn.style.side     = ft.BorderSide(1.5, ft.Colors.GREEN_400 if self.task_done else ft.Colors.BLUE_300)
        self.app.page.update()

    def handle_nav_change(self, e):
        index = e.control.selected_index
        routes = ["/home", "/schedule", "/stats", "/settings"]
        if index < len(routes):
            self.app.navigate_to(routes[index])

