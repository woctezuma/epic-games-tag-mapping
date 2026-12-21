# Epic Games Tag Mapping

This repository allows to compute an embedding of user tags, based on games on the Epic Games store.

![Tags for Fortnite](https://github.com/woctezuma/epic-games-tag-mapping/wiki/img/fortnite.png)

## Definition

A "tag" is a word or expression attached to a game, as can be seen [on the store page of the game "Fortnite"][fortnite].

## Requirements

-   Install [Python 3.10 or later][python].
-   Install the required packages:

```bash
pip install -r requirements.txt
```

-   For development (tests, linting), also install:

```bash
pip install -r requirements-dev.txt
```

## Data source

The file `data/page_mappings.json` contains the mapping between page slugs and sandbox IDs. It is included in the repository and was copied from [`woctezuma/epic-games-tracker`][egs-tracker]. Other files in `data/` are generated locally and ignored by git.

## Usage

To download tags to `data/poll_summary.json` and `data/poll_dictionary.json`, run:

```bash
python download_tags.py
```

Options:
- `-v` / `--verbose`: Enable debug logging and progress output
- `--locale LOCALE`: Set the locale for API queries (default: `en`)
- `--no-localizations`: Skip localizations in API queries and use tag IDs as display names

Download caches are separated by locale and localization settings. Failed requests are not cached and are retried on the next run.

To analyze the joint occurences of tags for each game, run:

```bash
python map_tags.py
```

Options:
- `-v` / `--verbose`: Enable debug logging

## Development

### Running tests

```bash
pytest
```

### Linting

```bash
ruff check .
ruff format --check .
```

To create a mapping of tags, run [`epic_games_tag_mapping.ipynb`][colab-notebook]
[![Open In Colab][colab-badge]][colab-notebook]

## Results

A 2D embedding is obtained by [**U**niform **M**anifold **A**pproximation and **P**rojection][umap-github] (UMAP) with the cosine metric.

### With the incidence matrix

This is the map of tags obtained with the [incidence matrix][wiki-incidence-matrix] as input.

![Map of Epic Games tags with the incidence matrix](https://github.com/woctezuma/epic-games-tag-mapping/wiki/img/incidence_matrix.png)

### With the adjacency matrix

This is the map of tags obtained with the [adjacency matrix][wiki-adjacency-matrix] as input.

![Map of Epic Games tags with the adjacency matrix](https://github.com/woctezuma/epic-games-tag-mapping/wiki/img/adjacency_matrix.png)

## References

- [Steam Tag Mapping][steam-tag-mapping]
- A [tracker for ratings and tags][madjoki-egs-ratings] (called "awards" there) on the Epic Games store
- A [tracker for ratings and achievements][egs-tracker]

<!-- Definitions -->

[python]: <https://www.python.org/downloads/>
[fortnite]: <https://store.epicgames.com/product/fortnite>
[wiki]: <https://github.com/woctezuma/epic-games-tag-mapping/wiki>
[steam-tag-mapping]: <https://github.com/woctezuma/steam-tag-mapping>
[madjoki-egs-ratings]: <https://github.com/nikop/epic-games-ratings>
[egs-tracker]: <https://github.com/woctezuma/epic-games-tracker>
[umap-github]: <https://github.com/lmcinnes/umap>
[wiki-incidence-matrix]: <https://en.wikipedia.org/wiki/Incidence_matrix>
[wiki-adjacency-matrix]: <https://en.wikipedia.org/wiki/Adjacency_matrix>
[colab-notebook]: <https://colab.research.google.com/github/woctezuma/epic-games-tag-mapping/blob/colab/epic_games_tag_mapping.ipynb>
[colab-badge]: <https://colab.research.google.com/assets/colab-badge.svg>
