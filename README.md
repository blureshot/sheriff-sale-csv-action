# Sheriff sale CSV check

Check county auction dates, judgments and bids and estimate potential surplus.

## Input and scope

CSV columns sale_date (YYYY-MM-DD), judgment (positive), opening_bid and optional sale_price. Use nonnegative plain amounts with up to 15 integer and two fractional digits. An opening bid above judgment triggers review. Potential surplus is max(0, sale price minus judgment), using opening bid as a scenario when price is absent. Excludes costs, liens and priorities. This arithmetic does not establish entitlement.

## Workflow

Set path to the input in the checkout. The errors output counts findings. Exit code 0 means success, 1 means findings or unreadable input. Requires Bash and Python 3.10+ on the runner. No packages or network access required for validation.

```yaml
name: Validate
on: [push, pull_request]
permissions:
  contents: read
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: blureshot/sheriff-sale-csv-action@v1
        id: audit
        with:
          path: data/input.csv
```

## Local check

```sh
python3 check.py tests/sample.csv
python3 -m unittest discover -s tests -v
```

## Reference

[CourtEquity](https://courtequity.com/) | [Usage guide](https://blureshot.github.io/sheriff-sale-csv-action/)

MIT license. See [LICENSE](LICENSE).
