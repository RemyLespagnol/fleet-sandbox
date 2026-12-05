# fleet-sandbox

A small, synthetic Python package. Its only purpose is to receive tickets delivered by agents during fleet-kit's
real-use validation. Everything in it is made up: no real data, no real service.

## Usage

```python
from fleet_sandbox.slugify import slugify

slugify("Hello, World!", lowercase=True)   # "hello-world"
```

```sh
fleet-sandbox slug "Hello, World!"
fleet-sandbox stats 3 1 4 1 5
```

## Development

```sh
pip install pytest ruff
pytest
ruff check .
```

See [CONTRIBUTING.md](CONTRIBUTING.md).
