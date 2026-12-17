# Repository scripts

## Build the topic-first question library

Run `python3 tools/scripts/build_question_library.py --dry-run` to audit source question counts and topic placement without writing files. When the audit looks right, run `python3 tools/scripts/build_question_library.py` to generate one canonical Markdown record per extracted source question, domain/subtopic indexes, and symlink aliases grouped by original source set. Existing phase and supplemental banks are preserved as archives. The generator refuses to overwrite a file that is not marked as generated.

After generation, rebuild the search index below so canonical question records are searchable and the historical banks and symlink aliases do not create duplicate search results.

## Rebuild the dashboard search index

Run `python3 tools/scripts/build_search_index.py` from the repository root after adding or changing Markdown guides, question banks, or diagrams. It rebuilds the root `search-index.json` used by the dashboard's full-text search. Question results include a focused route back into the matching guide section plus a link to the exact source line. Commit the refreshed index with the documentation changes so GitHub Pages can serve it.

The index includes Markdown files only. The supplied PDF remains searchable with the PDF viewer's built-in search.
