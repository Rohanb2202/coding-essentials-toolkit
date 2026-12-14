# Example briefing

A feature in a small Python web service. Researchers can now download their
search results as a CSV file. The briefing below is complete: it uses every
section, because the change adds behavior that users see.

---

## Briefing: download search results as a spreadsheet

In one line: Researchers can now download a whole search result as a CSV file
that opens in Excel. Before, they copied rows out of the page by hand.

### Why
Researchers copied results from the browser into Excel one page at a time, and
the column headers did not come with them. The request was a one-click
download of the full result, not only of the visible page.

### Approach
A new link on the results page sends the same search to the server again. The
server returns every matching row as a CSV file. It writes each row as soon as
it reads it, so a result of 50,000 rows never has to be held in memory at once.
Python's built-in `csv` module writes the file, and no new package was needed.

Considered and not taken: building the file in the browser from the rows on
the page, because that exports only the visible page. Excel output (.xlsx),
because it needs a new dependency (`openpyxl`) and Excel already opens CSV.

### How it works
1. The researcher clicks Download CSV on the results page.
2. The browser requests `/search/export` with the same search terms.
3. The server runs the search through the existing `search` module. It writes
   the header row, then each result row as it reads it.
4. The browser saves the file as `results-<date>.csv`.

### Components and packages
| Name | New or existing | What it does here | Why this one |
|---|---|---|---|
| `csv` (Python standard library) | already available | Writes the rows and quotes commas and quote marks inside fields | Built in, and it handles the quoting rules that hand-written code gets wrong |
| FastAPI `StreamingResponse` | already used | Sends the file while the server writes it | Memory use stays the same for large results |
| `search` module | project module, unchanged | Runs the query | The download and the page use the same query, so they always show the same rows |

### Files changed
4 files: 2 added, 2 modified, +118 and -3 lines, against `main`.

| File | Change | What and why |
|---|---|---|
| `app/export.py` | added | Turns search results into CSV rows, with a fixed column order |
| `app/routes.py` | modified | Adds the `/search/export` endpoint |
| `app/templates/results.html` | modified | Adds the Download CSV link |
| `tests/test_export.py` | added | Five tests: header row, quoting, empty result, 10,000 rows, same rows as the page |

### How it was checked
| Check | Result | Evidence |
|---|---|---|
| Unit and endpoint tests | passed | tested: `make test`, 47 passed, 5 of them new |
| Commas and quote marks inside a field | passed | tested: `test_quoting` writes `Smith, "Jr."` and reads it back unchanged |
| A large result | passed | tested: 10,000 rows exported in 1.2 s, and peak memory did not grow |
| The file opens in Excel | not run | inferred: standard CSV opens in Excel, but nobody opened this file in Excel |

Not checked: results above 10,000 rows. Names with accents in Excel on
Windows, which can misread UTF-8 text when the file has no byte-order mark.

Known problems: None.

### Decided for you: confirm or change
- The file is UTF-8 without a byte-order mark. Excel on Windows can show
  accented names wrongly. The mark fixes Excel, but it adds an invisible first
  character for other tools.
- The columns follow the order on the page. Hidden columns are not exported.
- There is no row limit, so a very large search exports every row.

### Try it yourself
1. Run `make run`, open http://localhost:8000, and search for `asthma`.
2. Click Download CSV. The browser saves `results-2026-12-14.csv`. It holds one
   header row plus the number of rows that the page header shows, for example
   "312 results".

### Talking points
- What: Researchers can download any search result as a spreadsheet in one
  click.
- Why: They copied results page by page, which was slow and lost the headers.
- How: The server runs the search again and streams the rows as CSV with
  Python's built-in CSV writer. No new dependency.
- Status: Tested up to 10,000 rows. Not yet opened in Excel on Windows.
- Next: Decide whether to add the byte-order mark for Excel on Windows.

Likely questions:
- Why not the Excel format? Excel already opens CSV, and .xlsx needs a new
  dependency.
- What happens with a million rows? The server streams the rows, so its memory
  use stays the same. The download is large, and a row limit is a small change
  if we want one.
