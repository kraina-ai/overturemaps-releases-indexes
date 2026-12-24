import json
from pathlib import Path

from overturemaestro.cache import (
    _get_local_release_cache_directory,
    _get_local_wide_form_release_cache_directory,
)
from overturemaestro.release_index import (
    MINIMAL_SUPPORTED_RELEASE_VERSION,
    get_available_release_versions,
)


def _load_theme_type_pairs(index_directory: Path) -> set[tuple[str, str]]:
    index_content_path = index_directory / "release_index_content.json"
    if not index_content_path.exists():
        return set()
    return {
        (entry["theme"], entry["type"])
        for entry in json.loads(index_content_path.read_text())
    }


def _is_index_complete(release: str) -> bool:
    # Indexes generated before OvertureMaestro 0.9.0 contain only types from the wide form,
    # so they have to be generated again with all types from the release.
    hierarchy_pairs = _load_theme_type_pairs(
        _get_local_wide_form_release_cache_directory(release)
    )
    all_pairs = _load_theme_type_pairs(_get_local_release_cache_directory(release))
    return bool(hierarchy_pairs) and all_pairs <= hierarchy_pairs


if __name__ == "__main__":
    releases = get_available_release_versions()
    releases = [
        release
        for release in releases
        if not _is_index_complete(release)
        and release >= MINIMAL_SUPPORTED_RELEASE_VERSION
    ]
    print(f"{releases=}")
