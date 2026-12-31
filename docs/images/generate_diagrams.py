"""Generate educational PNG diagrams for docs/theory.md."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle


OUT = Path(__file__).parent


def save(fig: plt.Figure, name: str) -> None:
    fig.savefig(OUT / name, dpi=180, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def qed_vs_qcd() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle("QED versus QCD: electric charge and color charge", fontsize=18)

    ax = axes[0]
    ax.set_title("QED: U(1), electric charge", fontsize=14)
    ax.set_xlim(-1, 1)
    ax.set_ylim(-1, 1)
    ax.axis("off")
    ax.add_patch(Circle((-.55, 0), .18, fc="#f4b400", ec="black"))
    ax.add_patch(Circle((.55, 0), .18, fc="#4285f4", ec="black"))
    ax.text(-.55, 0, "+", ha="center", va="center", fontsize=24)
    ax.text(.55, 0, "-", ha="center", va="center", fontsize=24)
    ax.add_patch(FancyArrowPatch((-.35, .10), (.35, .10),
                                 arrowstyle="<->", mutation_scale=18,
                                 color="#8e24aa", lw=2))
    ax.text(0, .28, "photon gamma", ha="center", fontsize=13)
    ax.text(0, -.55, "Electric charge is a scalar number.\n"
                    "The photon is neutral and does not self-interact.",
             ha="center", fontsize=11)

    ax = axes[1]
    ax.set_title("QCD: SU(3), color charge", fontsize=14)
    ax.set_xlim(-1, 1)
    ax.set_ylim(-1, 1)
    ax.axis("off")
    colors = ("#ea4335", "#34a853", "#4285f4")
    labels = ("R", "G", "B")
    for i, (color, label) in enumerate(zip(colors, labels)):
        angle = np.deg2rad(90 + i * 120)
        x, y = .55 * np.cos(angle), .55 * np.sin(angle)
        ax.add_patch(Circle((x, y), .16, fc=color, ec="black"))
        ax.text(x, y, label, ha="center", va="center", fontsize=13,
                color="white", weight="bold")
    ax.text(0, 0, "gluon", ha="center", va="center", fontsize=12)
    ax.text(0, -.55,
            "Color has three labels. Gluons carry\n"
            "color-anticolor and can interact with gluons.",
            ha="center", fontsize=11)
    save(fig, "qed_vs_qcd.png")


def rgb_color_charge() -> None:
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.set_title("RGB labels are internal SU(3) color states", fontsize=18)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    ax.axis("off")

    for i, (name, color) in enumerate(
            (("RED", "#ea4335"), ("GREEN", "#34a853"), ("BLUE", "#4285f4"))):
        x = 1 + i * 3.2
        ax.add_patch(Circle((x + .5, 4.5), .45, fc=color, ec="black"))
        ax.text(x + .5, 4.5, name[0], ha="center", va="center",
                fontsize=18, color="white", weight="bold")
        ax.text(x + .5, 3.55, name, ha="center", fontsize=12)
        ax.text(x + .5, 3.1, "q = (1,0,0), (0,1,0), or (0,0,1)",
                ha="center", fontsize=9)

    ax.add_patch(Rectangle((.5, .35), 5.1, 1.45, fc="#f1f3f4",
                           ec="#5f6368", lw=1.5))
    ax.text(3.05, 1.35, "BARYON: R + G + B", ha="center", fontsize=14,
            weight="bold")
    ax.text(3.05, .75, "|baryon> proportional to epsilon_ijk",
            ha="center", fontsize=11)

    ax.add_patch(Rectangle((6.35, .35), 5.1, 1.45, fc="#f1f3f4",
                           ec="#5f6368", lw=1.5))
    ax.text(8.9, 1.35, "MESON: COLOR + ANTICOLOR", ha="center",
            fontsize=14, weight="bold")
    ax.text(8.9, .75, "|meson> proportional to delta_ij",
            ha="center", fontsize=11)
    ax.text(6, 2.25,
            "These names are gauge labels, not visible light.",
            ha="center", fontsize=12, color="#b31412")
    save(fig, "rgb_color_charge.png")


def confinement_potential() -> None:
    r = np.linspace(.25, 4.0, 400)
    alpha = .5
    potential = -4 / 3 * alpha / r + .18 * r
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(r, potential, lw=3, color="#4285f4")
    ax.axhline(0, color="#5f6368", lw=1)
    ax.set_title("Quark-antiquark potential: Coulomb plus confinement",
                 fontsize=17)
    ax.set_xlabel("separation r")
    ax.set_ylabel("V(r)")
    ax.text(2.7, 0.25, "long distance: V(r) ~ sigma r",
            fontsize=12, color="#b31412")
    ax.text(.55, -.5, "short distance: Coulomb-like",
            fontsize=12, color="#0b8043")
    ax.annotate("string tension sigma", xy=(3.2, .576),
                xytext=(2.4, 1.2),
                arrowprops={"arrowstyle": "->", "color": "#5f6368"},
                fontsize=11)
    ax.grid(alpha=.25)
    save(fig, "confinement_potential.png")


def string_breaking() -> None:
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.set_title("Hard hit, stretched string, and string breaking",
                 fontsize=18)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.axis("off")

    ax.add_patch(Circle((1.2, 3.5), .28, fc="#ea4335", ec="black"))
    ax.text(1.2, 3.5, "q", ha="center", va="center", fontsize=16)
    ax.add_patch(Circle((10.8, 3.5), .28, fc="#4285f4", ec="black"))
    ax.text(10.8, 3.5, "qbar", ha="center", va="center", fontsize=14)
    ax.plot([1.5, 10.5], [3.5, 3.5], lw=7, color="#f4b400",
            solid_capstyle="round")
    ax.text(6, 4.1, "stretched color flux tube", ha="center", fontsize=13)
    ax.add_patch(FancyArrowPatch((1.2, 5.2), (2.2, 4.1),
                                 arrowstyle="->", mutation_scale=20,
                                 color="#b31412", lw=3))
    ax.text(.8, 5.7, "hard collision\nlarge momentum",
            fontsize=11, color="#b31412")

    ax.add_patch(Circle((5.1, 3.5), .22, fc="#34a853", ec="black"))
    ax.text(5.1, 3.5, "q", ha="center", va="center", fontsize=13)
    ax.add_patch(Circle((6.9, 3.5), .22, fc="#fbbc04", ec="black"))
    ax.text(6.9, 3.5, "qbar", ha="center", va="center", fontsize=12)
    ax.text(6, 2.8, "E_string reaches 2 m_q c^2",
            ha="center", fontsize=12)
    ax.plot([1.5, 4.8], [3.5, 3.5], lw=5, color="#f4b400")
    ax.plot([7.2, 10.5], [3.5, 3.5], lw=5, color="#f4b400")
    ax.text(3.2, 2.9, "broken string", ha="center", fontsize=11)
    ax.text(8.8, 2.9, "broken string", ha="center", fontsize=11)
    ax.text(6, 1.7,
            "String energy becomes a real q + qbar pair.\n"
            "The pair attaches to the broken ends.",
            ha="center", fontsize=13)
    ax.text(6, .55,
            "Repeated breaks and showers produce many color-neutral hadrons.",
            ha="center", fontsize=12, color="#0b8043")
    save(fig, "string_breaking.png")


def particle_jet() -> None:
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.set_title("A particle jet is a shower of hadrons, not one particle",
                 fontsize=18)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.axis("off")
    ax.add_patch(Circle((1.2, 3.5), .32, fc="#b31412", ec="black"))
    ax.text(1.2, 3.5, "hard\nparton", ha="center", va="center", fontsize=11,
            color="white")
    ax.add_patch(FancyArrowPatch((1.55, 3.5), (10.7, 3.5),
                                 arrowstyle="->", mutation_scale=22,
                                 color="#5f6368", lw=2))
    ax.text(6, 3.9, "energetic quark or gluon", ha="center", fontsize=12)

    rng = np.random.default_rng(3)
    for i in range(32):
        angle = rng.normal(0, .18)
        distance = rng.uniform(3.5, 9.5)
        x = 1.5 + distance
        y = 3.5 + distance * np.tan(angle)
        color = rng.choice(["#ea4335", "#34a853", "#4285f4",
                            "#fbbc04", "#9c27b0"])
        ax.add_patch(Circle((x, y), .10, fc=color, ec="black"))
        ax.plot([1.6, x], [3.5, y], lw=.8, alpha=.35, color="#5f6368")
    ax.text(6, 1.1,
            "Parton shower -> string breaking -> hadronization",
            ha="center", fontsize=13)
    ax.text(6, .55,
            "The collimated spray is called a particle jet.",
            ha="center", fontsize=14, color="#b31412", weight="bold")
    save(fig, "particle_jet.png")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    qed_vs_qcd()
    rgb_color_charge()
    confinement_potential()
    string_breaking()
    particle_jet()
    print("Generated:")
    for path in sorted(OUT.glob("*.png")):
        print(path.name)
