from itertools import groupby
import json

from packaging.version import Version

with open('cpython_releases.json') as file:
    release_json = json.load(file)
with open('cpython_release_files.json') as file:
    release_file_json = json.load(file)
releases = dict(sorted(
    (Version(o['name'].split(' ')[1]), o['resource_uri']) for o in release_json if o['release_date'] >= '2023-09'))
source_files = sorted((o['release'], o['url']) for o in release_file_json if o['is_source'])
source_by_release = {release: sorted(url[1] for url in urls) for release, urls in groupby(source_files, lambda x: x[0])}
source_by_ver = {str(ver): source_by_release[urls] for ver, urls in releases.items() if str(ver) == ver.base_version}
print(json.dumps(source_by_ver, indent=2))
