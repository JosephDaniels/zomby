
import tkinter as tk
from tkinter import ttk

POINT_COSTS = {
    8: 0,
    9: 1,
    10: 2,
    11: 3,
    12: 4,
    13: 5,
    14: 6,
    15: 8,
    16: 10,
    17: 13,
    18: 16
}

ATTRIBUTES = [
    "Strength",
    "Dexterity",
    "Constitution",
    "Intelligence",
    "Wisdom",
    "Charisma"
]


def choose_point_buy(human, budget=25):

    root = tk.Tk()
    root.title("Brain Rot - Attribute Allocation")
    root.geometry("420x470")
    root.resizable(False, False)

    stats = [8, 8, 8, 8, 8, 8]
    confirmed = {"value": False}

    # Header
    ttk.Label(
        root,
        text="ATTRIBUTE ALLOCATION",
        font=("Arial", 18, "bold")
    ).pack(pady=15)

    ttk.Label(
        root,
        text=f"Point Buy Budget: {budget}",
        font=("Arial", 11)
    ).pack()

    # Attribute display
    frame = ttk.Frame(root, padding=15)
    frame.pack(fill="both", expand=True)

    point_label = ttk.Label(
        root,
        text="Points Remaining: 25",
        font=("Arial", 13, "bold")
    )
    point_label.pack(pady=10)

    def calculate_spent():
        return sum(POINT_COSTS[value] for value in stats)

    def update_display():

        spent = calculate_spent()
        remaining = budget - spent

        point_label.config(
            text=f"Points Spent: {spent} / {budget}   |   Remaining: {remaining}"
        )

        for i in range(6):

            score_labels[i].config(text=str(stats[i]))

            modifier = (stats[i] - 10) // 2

            sign = "+" if modifier >= 0 else ""

            modifier_labels[i].config(
                text=f"Modifier: {sign}{modifier}"
            )

            minus_buttons[i].config(
                state="normal" if stats[i] > 8 else "disabled"
            )

            if stats[i] < 18:
                next_cost = POINT_COSTS[stats[i] + 1] - POINT_COSTS[stats[i]]
                can_afford = remaining >= next_cost
            else:
                can_afford = False

            plus_buttons[i].config(
                state="normal" if can_afford else "disabled"
            )

    def increase_stat(i):

        if stats[i] < 18:
            next_cost = POINT_COSTS[stats[i] + 1] - POINT_COSTS[stats[i]]

            if budget - calculate_spent() >= next_cost:
                stats[i] += 1

        update_display()

    def decrease_stat(i):

        if stats[i] > 8:
            stats[i] -= 1

        update_display()

    score_labels = []
    modifier_labels = []
    plus_buttons = []
    minus_buttons = []

    # Create attribute rows
    for i, attribute in enumerate(ATTRIBUTES):

        row = ttk.Frame(frame)
        row.pack(fill="x", pady=7)

        ttk.Label(
            row,
            text=attribute,
            width=15,
            font=("Arial", 11, "bold")
        ).pack(side="left")

        minus = ttk.Button(
            row,
            text="-",
            width=3,
            command=lambda i=i: decrease_stat(i)
        )
        minus.pack(side="left", padx=3)

        minus_buttons.append(minus)

        score = ttk.Label(
            row,
            text="8",
            width=3,
            font=("Arial", 14, "bold"),
            anchor="center"
        )
        score.pack(side="left")

        score_labels.append(score)

        plus = ttk.Button(
            row,
            text="+",
            width=3,
            command=lambda i=i: increase_stat(i)
        )
        plus.pack(side="left", padx=3)

        plus_buttons.append(plus)

        modifier = ttk.Label(
            row,
            text="Modifier: -1",
            width=12
        )
        modifier.pack(side="left", padx=5)

        modifier_labels.append(modifier)

    # Confirmation
    def confirm():

        human.set_stats(stats.copy())
        confirmed["value"] = True
        root.destroy()

    ttk.Button(
        root,
        text="Confirm Attributes",
        command=confirm
    ).pack(pady=15)

    update_display()

    root.mainloop()

    return confirmed["value"]
