# Roam Here

A directory of real places you can explore in a browser.

[Browse the directory](WORLDS.md) · [Explore the globe](https://roamhere.org) · [Download JSON](https://raw.githubusercontent.com/ivo/roamhere/main/worlds.json)

## Contribute

[Suggest a place](https://github.com/ivo/roamhere/issues/new?template=1-add-a-place.yml) · [Send news](https://github.com/ivo/roamhere/issues/new?template=2-send-news.yml) · [Correct or remove an entry](https://github.com/ivo/roamhere/issues/new?template=3-correct-or-remove.yml)

Issues are public. For private requests, email [mail@roamhere.org](mailto:mail@roamhere.org).

## Basic rules

Each game shows a real place in 3D at eye level. Players can move freely and play for free in a browser without an account. Disclose any advertising.

## Pull requests

Add or edit one file in [worlds/](worlds/) using the [schema](schema/roam-here.schema.json). Use public credits only. Leave `checked` unset for new games until a maintainer has played them.

Run `python3 tools/build.py` and include the updated `worlds.json` and `WORLDS.md`. Run `python3 tools/build.py --check` to verify the result. The globe and directory show only entries with a `checked` date.

## Licence

The directory is [CC0](https://creativecommons.org/publicdomain/zero/1.0/), except for administrative boundaries marked `"basis": "stated"` (© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL). The validation code is [MIT](LICENSE). Games belong to their creators.
