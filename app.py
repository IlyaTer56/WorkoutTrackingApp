import flet as ft
import sqlite3
from datetime import datetime

DB = "workouts.db"


def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS workouts(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        exercise TEXT,
        sets INTEGER,
        reps INTEGER,
        weight REAL
    )
    """)

    conn.commit()
    conn.close()


def add_workout(date, exercise, sets, reps, weight):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
    INSERT INTO workouts
    (date, exercise, sets, reps, weight)
    VALUES (?, ?, ?, ?, ?)
    """, (date, exercise, sets, reps, weight))

    conn.commit()
    conn.close()


def get_workouts():
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
    SELECT *
    FROM workouts
    ORDER BY id DESC
    """)

    data = c.fetchall()

    conn.close()
    return data


def main(page: ft.Page):

    init_db()

    page.title = "Workout Tracker"
    page.window.width = 900
    page.window.height = 700
    page.padding = 20
    page.theme_mode = ft.ThemeMode.DARK

    exercise = ft.TextField(label="Упражнение")
    sets = ft.TextField(label="Подходы")
    reps = ft.TextField(label="Повторения")
    weight = ft.TextField(label="Вес (кг)")

    history = ft.Column(scroll=ft.ScrollMode.AUTO)

    def load_history():

        history.controls.clear()

        rows = get_workouts()

        for item in rows:

            history.controls.append(
                ft.Card(
                    content=ft.Container(
                        padding=15,
                        content=ft.Column([
                            ft.Text(
                                item[2],
                                size=20,
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Text(
                                f"{item[3]} подходов × "
                                f"{item[4]} повторений"
                            ),
                            ft.Text(
                                f"{item[5]} кг"
                            ),
                            ft.Text(
                                item[1],
                                color=ft.Colors.GREY
                            )
                        ])
                    )
                )
            )

        page.update()

    def save(e):

        if not exercise.value:
            return

        add_workout(
            datetime.now().strftime("%d.%m.%Y"),
            exercise.value,
            int(sets.value or 0),
            int(reps.value or 0),
            float(weight.value or 0),
        )

        exercise.value = ""
        sets.value = ""
        reps.value = ""
        weight.value = ""

        load_history()

    add_btn = ft.ElevatedButton(
        "Добавить тренировку",
        icon=ft.Icons.ADD,
        on_click=save
    )

    page.add(
        ft.Row(
            [
                ft.Container(
                    width=320,
                    padding=20,
                    bgcolor=ft.Colors.BLUE_GREY_900,
                    border_radius=12,
                    content=ft.Column(
                        [
                            ft.Text(
                                "Новая тренировка",
                                size=28
                            ),
                            exercise,
                            sets,
                            reps,
                            weight,
                            add_btn
                        ]
                    )
                ),

                ft.VerticalDivider(),

                ft.Container(
                    expand=True,
                    content=ft.Column(
                        [
                            ft.Text(
                                "История",
                                size=28
                            ),
                            history
                        ]
                    )
                )
            ],
            expand=True
        )
    )

    load_history()


ft.app(target=main)
