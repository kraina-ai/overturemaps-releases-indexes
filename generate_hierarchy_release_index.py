import sys

from overturemaestro.cache import _get_local_hierarchy_release_cache_directory
from overturemaestro.hierarchy_index import (
    _generate_index_file,
    _get_hierarchy_release_index_file_name,
)

if __name__ == "__main__":
    release_version = sys.argv[1]
    theme_type_tuple = sys.argv[2]
    theme_value, type_value = theme_type_tuple.split("|")
    _generate_index_file(
        theme=theme_value,
        type=type_value,
        release=release_version,
        index_file_path=_get_local_hierarchy_release_cache_directory(release_version)
        / _get_hierarchy_release_index_file_name(theme_value, type_value),
    )
