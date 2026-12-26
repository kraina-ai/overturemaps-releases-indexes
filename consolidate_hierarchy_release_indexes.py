import sys

from overturemaestro.cache import _get_local_hierarchy_release_cache_directory
from overturemaestro.hierarchy_index import _generate_hierarchy_release_index

if __name__ == "__main__":
    release_version = sys.argv[1]
    # existing files are kept, so only their list with hashes is generated
    is_consolidated = _generate_hierarchy_release_index(
        release=release_version,
        index_location_path=_get_local_hierarchy_release_cache_directory(
            release_version
        ),
        verbosity_mode="verbose",
    )
    if not is_consolidated:
        sys.exit(1)
