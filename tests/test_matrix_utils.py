from unittest.mock import patch

import numpy as np
import pytest

from src.matrix_utils import get_adjacency_matrix, get_tag_joint_game_matrix


def test_get_tag_joint_game_matrix():
    games = {
        "game1": {"1": 10, "2": 20},
        "game2": {"2": 5, "3": 15},
    }
    tags = ["1", "2", "3"]

    with patch("src.matrix_utils.np.savetxt"):
        matrix = get_tag_joint_game_matrix(games, tags, verbose=False)

    assert matrix.shape == (3, 2)
    assert matrix[0, 0] == 1
    assert matrix[0, 1] == 0
    assert matrix[1, 0] == 1
    assert matrix[1, 1] == 1
    assert matrix[2, 0] == 0
    assert matrix[2, 1] == 1


def test_get_adjacency_matrix_diagonal_zero():
    joint_matrix = np.array([[1, 0], [1, 1], [0, 1]], dtype=int)

    adj_matrix = get_adjacency_matrix(joint_matrix, verbose=False)

    assert adj_matrix.shape == (3, 3)
    assert np.allclose(np.diag(adj_matrix), 0)
    assert np.isclose(adj_matrix.sum(), 1.0)


def test_get_adjacency_matrix_rejects_zero_total_weight():
    joint_matrix = np.zeros((2, 2), dtype=int)

    with pytest.raises(ValueError, match="zero total weight"):
        get_adjacency_matrix(joint_matrix, verbose=False)
