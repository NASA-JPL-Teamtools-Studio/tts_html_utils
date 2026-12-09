# tts_html_utils

HTML utilities for building components and HTML reports from Python.

## Pages

- [Base](base.md): base classes for HTML components.
- [Compiler](compiler.md): assembles components into a document.
- [List](list.md), [Misc](misc.md), [Navigation](navigation.md), [Plot](plot.md), [Table](table.md), [Text](text.md): HTML element components.
- [Agent skills](agents/README.md): per-repo instance data for agent skills.

## Building the docs

Built HTML is never committed to a branch. `site/` is gitignored.

```
mkdocs build --strict --site-dir site
```

CI runs the build and then `tts-docs-publish` on every push that changes the docs, which publishes the site to `gh-pages` under the branch's folder.
