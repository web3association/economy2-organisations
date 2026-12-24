# Organisations

The `economy2-organisations` repository holds the [Economy2 documentation](navigation.md) on who should be paid, who should decide and what happens when the people involved change. The intended site is [organisations.economy2.org](https://organisations.economy2.org).

The [Overview](content/overview.md) explains the origins of the proposal. The [five requirements](content/temporary-financial-and-governance-rights/essential-requirements-and-optional-choices.md) and [verification guidance](content/implementation-and-organisational-lifecycle/verifying-adoption.md) define the basis for an adoption claim.

## Source

Each page in [content](content/) has a single H1 title. Its entry in [navigation.md](navigation.md) uses that exact title. Link to neighbouring pages by relative Markdown path including the extension. Put illustrations in [assets/images](assets/images/) and include alternative text. Use blank lines between paragraphs. The exporter adds GitBook spacing and maps the Overview to the homepage.

## Checking both sites

The pull request workflow checks navigation, relative page links, images,
GitBook spacing and Mintlify generation and style. Download the `published-sites`
artifact to inspect both complete outputs, including GitBook's hidden files.

To build locally, use Python 3.11 and a checkout of
[docs-tooling](https://github.com/web3association/docs-tooling) at the
revision pinned in [the workflow](.github/workflows/docs-check.yml).
Choose an output directory that does not already exist.

```sh
python3.11 /path/to/docs-tooling/build_sites.py build
```

## Publishing

After a successful build on `main`, GitHub Actions pushes changed outputs
together to `publish/gitbook` and `publish/mintlify`. Each generated commit
records its source revision. The workflow can also be run manually on `main`.
Use the root of each branch as the corresponding site's publishing directory.

Keep both branches output-only. Disable edits from the hosted editors.
A branch tip with an unexpected commit subject stops publication so that
any external edits can be reviewed and reconciled with the Markdown source.
