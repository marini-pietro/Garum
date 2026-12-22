"""Price and nutrition analytics window for the Garum application."""

# Local imports
from garum.gui.theme import ThemePalette

# Third party imports
import flet as ft


def build_analytics_page(palette: ThemePalette) -> ft.Control:
    """Build the price and nutrition analytics landing window."""

    return ft.Container(
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "Price & Nutrition Analytics", size=28, weight=ft.FontWeight.BOLD
                ),
                ft.Text(
                    "Review spending and nutrition trends over time.",
                    color=palette.muted,
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
        ),
        alignment=ft.Alignment.CENTER,
        expand=True,  # Allow the container to expand and fill the available space
        padding=24,
    )
