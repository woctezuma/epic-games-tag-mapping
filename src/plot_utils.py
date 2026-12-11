from typing import Any

import matplotlib.pyplot as plt
import numpy as np
import numpy.typing as npt


def plot_umap(
    embedding: npt.NDArray[np.float64],
    names: list[str],
    delta_font: float = 1e-4,
    display_title: bool = False,
) -> None:
    plt.scatter(embedding[:, 0], embedding[:, 1])
    plt.xticks([])
    plt.yticks([])
    plt.box(False)

    if display_title:
        plt.title("UMAP projection of Epic Games tags")

    add_labels_to_plot(plt, embedding, names, delta_font)


def add_labels_to_plot(
    plt: Any,
    embedding: npt.NDArray[np.float64],
    names: list[str],
    delta_font: float = 1e-4,
) -> None:
    for index, (name, (x, y)) in enumerate(zip(names, embedding, strict=True)):
        dx = x - embedding[:, 0]
        dx[index] = 1
        dy = y - embedding[:, 1]
        dy[index] = 1
        this_dx = dx[np.argmin(np.abs(dy))]
        this_dy = dy[np.argmin(np.abs(dx))]
        if this_dx > 0:
            horizontalalignment = "left"
            x_new = x + delta_font
        else:
            horizontalalignment = "right"
            x_new = x - delta_font
        if this_dy > 0:
            verticalalignment = "bottom"
            y_new = y + delta_font
        else:
            verticalalignment = "top"
            y_new = y - delta_font
        plt.text(
            x_new,
            y_new,
            name,
            size=10,
            horizontalalignment=horizontalalignment,
            verticalalignment=verticalalignment,
            bbox={
                "facecolor": "w",
                "alpha": 0.6,
            },
        )

    plt.xlim(
        embedding[:, 0].min() - 10 * delta_font * embedding[:, 0].ptp(),
        embedding[:, 0].max() + 10 * delta_font * embedding[:, 0].ptp(),
    )
    plt.ylim(
        embedding[:, 1].min() - 10 * delta_font * embedding[:, 1].ptp(),
        embedding[:, 1].max() + 10 * delta_font * embedding[:, 1].ptp(),
    )
