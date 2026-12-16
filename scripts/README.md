# Repository scripts

## Rebuild the dashboard search index

Run `python3 scripts/build_search_index.py` from the repository root after adding or changing Markdown guides, question banks, or diagrams. It rebuilds the root `search-index.json` used by the dashboard's full-text search. Commit the refreshed index with the documentation changes so GitHub Pages can serve it.

The index includes Markdown files only. The supplied PDF remains searchable with the PDF viewer's built-in search.
