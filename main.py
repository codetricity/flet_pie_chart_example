from enum import Enum
import flet as ft
import flet_charts as fch


class ChartColor(str, Enum):
    PINK = "#FE9EC7"
    YELLOW = "#F9F6C4"
    LIGHT_BLUE = "#89D4FF"
    BLUE = "#44ACFF"


def chart_labels():
    return ft.Column(
        controls=[
            ft.Container(
                content=ft.Text("Geographic", size=60),
            ),
            ft.Container(
                content=ft.Text("Attendee Distribution", size=60),
            ),
            ft.Container(
                content=ft.Row(
                    controls=[
                        ft.Container(height=40, width=40, bgcolor=ChartColor.PINK),
                        ft.Text("North America", size=20),
                        ft.Container(height=40, width=40),
                        ft.Container(
                            height=40, width=40, bgcolor=ChartColor.LIGHT_BLUE
                        ),
                        ft.Text("Europe", size=20),
                    ],
                    expand=True,
                ),
                expand=True,
            ),
        ]
    )


def main(page: ft.Page):

    normal_border = ft.BorderSide(3, ft.Colors.GREY_300)
    hovered_border = ft.BorderSide(6, ft.Colors.GREY_700)
    normal_title_style = ft.TextStyle(
        size=14, color=ft.Colors.GREY_700, weight=ft.FontWeight.BOLD
    )
    hover_title_style = ft.TextStyle(
        size=32,
        color=ft.Colors.BLACK_54,
        weight=ft.FontWeight.BOLD,
        shadow=ft.BoxShadow(blur_radius=2, color=ft.Colors.BLACK_54),
    )

    def on_chart_event(e: fch.PieChartEvent):
        for idx, section in enumerate(chart.sections):
            if idx == e.section_index:
                section.border_side = (
                    hovered_border if idx == e.section_index else normal_border
                )
                section.title_style = (
                    hover_title_style if idx == e.section_index else normal_title_style
                )
            else:
                section.border_side = normal_border
                section.title_style = normal_title_style
        chart.update()

    chart = fch.PieChart(
        on_event=on_chart_event,
        sections=[
            fch.PieChartSection(value=35, radius=80, color=ChartColor.PINK, title="35"),
            fch.PieChartSection(
                value=65, color=ChartColor.LIGHT_BLUE, radius=80, title="65"
            ),
        ],
        expand=True,
    )

    page.add(ft.Row(controls=[chart_labels(), chart]))


if __name__ == "__main__":
    ft.run(main)
