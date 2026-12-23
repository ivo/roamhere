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

- **Directory data and original descriptions.** Roam Here contributors share their rights in these contributions under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). You can reuse them commercially without attribution, subject to the exceptions below.
- **OpenStreetMap boundaries.** In [worlds/](worlds/) and [worlds.json](worlds.json), the administrative boundaries marked `"basis": "stated"` are © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) and are covered by the [Open Database Licence 1.0 (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/). Keep the attribution and licence when redistributing these boundaries.
- **Validation code.** The [MIT licence](LICENSE) applies to the [validation and build tools](tools/). Keep the copyright and permission notices with copies or substantial portions of the code.
- **Third-party material.** Games, screenshots, trademarks and material from linked sources retain their own terms. These licences grant no rights to that material.

For a pull request, contribute only data and original wording you can share under CC0. Identify any separately licensed material and its source. For news and place suggestions, link to the source and summarise it in your own words.
