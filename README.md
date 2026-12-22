# Organisations

The `economy2-organisations` repository holds the [Economy2 documentation](navigation.md) on who should be paid, who should decide and what happens when the people involved change. The intended site is [organisations.economy2.org](https://organisations.economy2.org).

The [Overview](content/overview.md) explains the origins of the proposal. The [five requirements](content/temporary-financial-and-governance-rights/essential-requirements-and-optional-choices.md) and [verification guidance](content/implementation-and-organisational-lifecycle/verifying-adoption.md) define the basis for an adoption claim.

## Source

Each page in [content](content/) has a single H1 title. Its entry in [navigation.md](navigation.md) uses that exact title. Link to neighbouring pages by relative Markdown path including the extension. Put illustrations in [assets/images](assets/images/) and include alternative text. Use blank lines between paragraphs. The exporter adds GitBook spacing and maps the Overview to the homepage.

## Build

Use Python 3.11 and the revision of [docs-tooling](https://github.com/web3association/docs-tooling) pinned in [the workflow](.github/workflows/docs-check.yml). Choose a fresh output directory.

```sh
python3.11 scripts/build.py /path/to/docs-tooling build
```

The wrapper registers Organisations in a temporary copy of the shared exporter. Both the exporter and the original checker use that registration. It leaves the tooling checkout intact.

## Publishing

The workflow checks both outputs on pull requests. A successful main build can publish to the GitBook and Mintlify output branches. Use their roots as the hosted sources. Edit the Markdown sources on a topic branch and merge them into main after review. The publishing settings live under [publishing](publishing/).
