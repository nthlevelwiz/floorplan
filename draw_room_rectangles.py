"""
Draw simplified room rectangles for the two provided floor-plan images.

This is NOT a CAD trace. It is a clean block-out: each room/area is represented
as a rectangle with an approximate position and size so you can revise quickly.

Run:
    python draw_room_rectangles.py

Outputs:
    floor_rectangles.png
    floor_rectangles.svg
"""

from dataclasses import dataclass
from typing import List, Tuple
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


@dataclass
class Room:
    name: str
    x: float
    y: float
    w: float
    h: float


def draw_plan(ax, rooms: List[Room], title: str, bounds: Tuple[float, float, float, float]):
    """Draw one simplified rectangular room plan."""
    xmin, ymin, xmax, ymax = bounds

    # light grid for easy coordinate editing
    ax.set_xticks(range(int(xmin), int(xmax) + 1, 10))
    ax.set_yticks(range(int(ymin), int(ymax) + 1, 10))
    ax.grid(True, linewidth=0.3, alpha=0.35)

    for r in rooms:
        ax.add_patch(Rectangle((r.x, r.y), r.w, r.h, fill=False, linewidth=1.6))
        ax.text(
            r.x + r.w / 2,
            r.y + r.h / 2,
            r.name,
            ha="center",
            va="center",
            fontsize=7,
            wrap=True,
        )

    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymin, ymax)
    ax.set_aspect("equal", adjustable="box")
    ax.invert_yaxis()  # makes y behave like image coordinates: top = 0
    ax.set_title(title, fontsize=12)
    ax.tick_params(labelsize=6)


# ---------------------------------------------------------------------
# Plan A: rough rectangular block-out of first uploaded image
# ---------------------------------------------------------------------
plan_a = [
    # left / lower-left zone
    Room("large open / hall", 0, 0, 28, 26),
    Room("office", 0, 47, 19, 14),
    Room("small rooms", 19, 47, 20, 14),
    Room("large room", 0, 62, 39, 34),
    Room("inner room", 17, 68, 17, 14),

    # upper-center zone
    Room("corridor / entry", 30, 0, 26, 45),
    Room("storage / service", 30, 8, 16, 30),
    Room("toilets", 42, 35, 16, 14),
    Room("office", 56, 0, 18, 20),
    Room("small office", 56, 20, 18, 15),
    Room("restroom block", 56, 35, 18, 14),

    # central open core
    Room("central open area", 40, 50, 50, 30),
    Room("long central room", 38, 34, 52, 16),
    Room("small rooms", 38, 80, 35, 16),

    # right-center / upper-right zone
    Room("classroom", 90, 15, 30, 30),
    Room("classroom", 120, 15, 28, 30),
    Room("open room", 148, 7, 48, 38),
    Room("small office", 196, 20, 24, 25),
    Room("corridor", 148, 45, 48, 12),
    Room("restrooms", 148, 57, 26, 19),
    Room("service rooms", 196, 45, 24, 42),

    # lower-right zone
    Room("classroom", 90, 72, 40, 24),
    Room("classroom", 130, 72, 46, 24),
    Room("large lower room", 90, 96, 86, 24),
    Room("right offices", 176, 87, 44, 33),
]


# ---------------------------------------------------------------------
# Plan B: rough rectangular block-out of second uploaded image
# ---------------------------------------------------------------------
plan_b = [
    # left wing
    Room("offices", 0, 0, 32, 36),
    Room("restrooms", 32, 0, 16, 36),
    Room("support", 48, 0, 28, 36),
    Room("office", 0, 36, 28, 28),
    Room("open work area", 28, 36, 48, 28),
    Room("conference", 0, 64, 36, 36),

    # central wing
    Room("classroom", 76, 0, 48, 36),
    Room("classroom", 124, 0, 46, 36),
    Room("corridor", 76, 36, 94, 16),
    Room("large open room", 76, 52, 94, 48),
    Room("small meeting", 128, 70, 36, 30),

    # lower-center / commons
    Room("workstations", 36, 64, 70, 36),
    Room("commons / assembly", 0, 100, 106, 34),
    Room("round tables area", 106, 100, 64, 34),

    # right wing
    Room("stair / lobby", 170, 0, 22, 52),
    Room("seminar room", 192, 0, 52, 36),
    Room("office / meeting", 244, 0, 36, 36),
    Room("collab space", 192, 36, 52, 32),
    Room("small rooms", 244, 36, 36, 32),
    Room("corridor", 170, 52, 110, 16),
    Room("large room", 170, 68, 70, 46),
    Room("service / toilets", 240, 68, 40, 46),
    Room("covered exterior / deck", 170, 114, 110, 20),
]


def main():
    fig, axes = plt.subplots(2, 1, figsize=(16, 12), constrained_layout=True)

    draw_plan(axes[0], plan_a, "Simplified room rectangles — image 1", (0, 0, 220, 120))
    draw_plan(axes[1], plan_b, "Simplified room rectangles — image 2", (0, 0, 280, 135))

    fig.savefig("floor_rectangles.png", dpi=200)
    fig.savefig("floor_rectangles.svg")
    plt.show()


if __name__ == "__main__":
    main()
