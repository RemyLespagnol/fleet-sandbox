# fleet-sandbox

A small, synthetic Python package. Its only purpose is to receive tickets delivered by agents during fleet-kit's
real-use validation. Everything in it is made up: no real data, no real service.

## Usage

```python
from fleet_sandbox.slugify import slugify

print(slugify("Hello, World!"))  # hello-world
```

```sh
fleet-sandbox slug "Hello, World!"
fleet-sandbox stats 3 1 4 1 5
```

Output of the stats command:

```text
count   5
mean    2.8
median  3
stdev   1.78885
minimum 1
maximum 5
distinct 4
```

## Development

```sh
pip install pytest ruff
pytest
ruff check .
```

See [CONTRIBUTING.md](CONTRIBUTING.md).
