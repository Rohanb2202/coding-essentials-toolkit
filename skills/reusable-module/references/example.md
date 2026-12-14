# Reusable module: an example report

Referenced from `SKILL.md`. The feature: a nightly job that downloads result
files from the instruments of a partner lab, reads them, and loads the results
into the analysis database. Three candidates came up during the build.

## Candidates

| Candidate | What it does, without domain words | Where it lives now | Other users, by name |
|---|---|---|---|
| `retry_download` | Retries an HTTP request with exponential backoff and jitter | `jobs/nightly/fetch.py` | The billing export, the report mailer |
| `read_instrument_file` | Reads a CSV file whose first lines hold `key: value` metadata before the header row | `jobs/nightly/parse.py` | The QC dashboard and the calibration tool, each in its own repository |
| `partner_lab_name` | Maps an instrument serial number to the lab that owns it | `jobs/nightly/labs.py` | None |

## Report

| Candidate | Verdict | The gap it closes, or the option that wins | Evidence | Next step |
|---|---|---|---|---|
| `retry_download` | Reuse | `tenacity` already does this: `wait_random_exponential` gives exponential backoff with jitter | verified: the `tenacity` documentation | Adopt `tenacity` through `dependency-choice`, and delete `retry_download` |
| `read_instrument_file` | Extract | The QC dashboard and the calibration tool each have their own reader, and both drop the metadata. `pandas.read_csv` with `skiprows` drops it too. No package in the private index reads it. | tested: a file with nine metadata lines. Both internal readers return no metadata, and the candidate returns all nine keys with the rows. | Extract to `packages/instrument-files`, and move the two internal readers onto it. Both users are in other repositories, so publish it. Use the private index, because the file format belongs to the partner. |
| `partner_lab_name` | Keep local | Fails the reuse gate: no second user, and the mapping is domain data | None needed | Stays in the job. `CHANGELOG.md` records that it was considered. |

## Gap statement for the extracted package

> The two internal readers and `pandas.read_csv` do not return the metadata
> lines. `instrument-files` returns them with the rows, shown by a test on a
> file with nine metadata lines (tested).

## What the person decided

- Publish `instrument-files` 0.1.0 to the private index, not to pypi.org,
  because the partner's file format is not public.
- The QC dashboard and the calibration tool move to the package in their next
  iteration. Until then, the package has one user, so it stays at 0.x.
