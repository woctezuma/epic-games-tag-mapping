import logging

import numpy as np
import numpy.typing as npt

from src.data_utils import JOINT_MATRIX_FNAME

logger = logging.getLogger(__name__)


def get_tag_joint_game_matrix(
    games: dict[str, dict[str, int]],
    tags: list[str],
    verbose: bool = True,
) -> npt.NDArray[np.int64]:
    tag_joint_game_matrix = np.zeros([len(tags), len(games)], dtype=int)

    for game_index, game_tags in enumerate(games.values()):
        for tag_index, tag in enumerate(tags):
            if tag in game_tags:
                tag_joint_game_matrix[tag_index][game_index] += 1

    if verbose:
        logger.info("Tag-joint-game matrix shape: %s", tag_joint_game_matrix.shape)

    np.savetxt(JOINT_MATRIX_FNAME, tag_joint_game_matrix, fmt="%d")

    return tag_joint_game_matrix


def get_adjacency_matrix(
    tag_joint_game_matrix: npt.NDArray[np.int64] | None = None,
    verbose: bool = True,
) -> npt.NDArray[np.float64]:
    if tag_joint_game_matrix is None:
        tag_joint_game_matrix = np.loadtxt(JOINT_MATRIX_FNAME)

    tags_adjacency_matrix = np.matmul(
        tag_joint_game_matrix,
        tag_joint_game_matrix.transpose(),
    )

    for tag_index in range(tags_adjacency_matrix.shape[0]):
        tags_adjacency_matrix[tag_index][tag_index] = 0

    tags_adjacency_matrix = tags_adjacency_matrix.astype(float)
    total = tags_adjacency_matrix.sum()
    if total == 0:
        raise ValueError("Cannot normalize an adjacency matrix with zero total weight.")
    tags_adjacency_matrix /= total

    if verbose:
        logger.info("Adjacency matrix shape: %s", tags_adjacency_matrix.shape)

    return tags_adjacency_matrix
