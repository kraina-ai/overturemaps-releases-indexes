import sys

from overturemaestro.cache import _get_local_wide_form_release_cache_directory
from overturemaestro.hierarchy_index import _generate_hierarchy_release_index

if __name__ == "__main__":
    release_version = sys.argv[1]
    is_generated = _generate_hierarchy_release_index(
        release=release_version,
        ignore_cache=True,
        # directory name is kept, so older versions of OvertureMaestro can use the same files
        index_location_path=_get_local_wide_form_release_cache_directory(
            release_version
        ),
        verbosity_mode="verbose",
    )
    if not is_generated:
        sys.exit(1)
