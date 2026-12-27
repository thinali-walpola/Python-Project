print('------------------------------   Build A Vision Checker  -----------------------------')

releases = (
    (1, 9, 0), (2, 0, 0), (1, 9, 1), (2, 1, 0),
    (2, 1, 1), (2, 2, 0), (1, 9, 2), (2, 2, 1)
)

def check_for_update(installed, releases):
    sorted_releases = sorted(releases, reverse=True)
    latest = sorted_releases[0]

    if installed not in releases:
        return ('not a known release', latest)


status, latest_version = check_for_update((3, 0, 0), releases)

print('Status:', status)
print('Latest version:', latest_version)
