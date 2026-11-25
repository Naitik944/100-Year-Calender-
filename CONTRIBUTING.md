# Contributing

Thanks for your interest in improving PyCalender.

## Development setup

Use Python 3.10 or newer, then install the project in editable mode:

```bash
python -m pip install -e .
```

## Tests

Run the complete test suite before opening a pull request:

```bash
python -m unittest discover -v
```

## Pull requests

- Keep changes focused and compatible with the documented public API.
- Add or update tests for behavior changes.
- Update the README or changelog when user-visible behavior changes.
- Do not add runtime dependencies without a clear need.
