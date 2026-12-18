# Container Image Inventory

Offline container image reference and deployment inventory policy review.

**Python 3.10+ · No runtime dependencies · Offline-first · JSON / CSV / Markdown / HTML**

## Why use it?

Inspect image references and digest formatting, flag floating tags, identify inconsistent versions across services, and identify missing ownership metadata.

## Quick start

```bash
git clone https://github.com/Madi007234/container-image-inventory.git
cd container-image-inventory
python app.py examples/sample.json
python app.py examples/sample.json --format html --output report.html
```

Open `report.html` in any browser. The report includes summary metrics and a searchable table; it requires no server or JavaScript libraries.

## Example input

```json
{
  "services": [
    {
      "name": "api",
      "image": "registry.example.test/platform/api:1.4.0",
      "owner": "platform"
    },
    {
      "name": "worker",
      "image": "registry.example.test/platform/api:latest",
      "owner": "platform"
    },
    {
      "name": "cache",
      "image": "redis:7.2",
      "owner": ""
    }
  ]
}
```

## CLI reference

| Option | Purpose |
| --- | --- |
| `FILE` | JSON input with the structure shown above |
| `--format json\|csv\|markdown\|html` | Select format (default JSON) |
| `--output PATH` | Write locally instead of printing |
| `--strict` | Exit 2 when actionable findings exist; invalid input exits 1 |

## Architecture

```mermaid
flowchart LR
    A[JSON input] --> B[Domain validation]
    B --> C[Analysis engine]
    C --> D[Structured result]
    D --> E[JSON / CSV / Markdown / HTML]
```

`app.py` handles arguments, `container_image_inventory/engine.py` owns domain rules, `reporting.py` renders results, and `tests/` exercises correctness and failure cases.

## Example report

[Open the generated demonstration report](examples/demo.html) (download and open locally). All example data is synthetic.

## Development

```bash
python -m unittest discover -s tests -v
```

## Assumptions and limitations

Checks reference policy only. It does not contact registries, download images, inspect SBOMs or find CVEs. Pair with a trusted scanner for vulnerability management.

## Contributing

Open an issue describing a reproducible example, expected result, and actual result. Add a test for domain changes; never include credentials or private data.

## Project status

Version 0.2.0 is an educational, AI-assisted portfolio prototype. It is not a certified or production-grade product. Test on representative inputs before use.


## Local summary / Сводка

Counts distinct image names with at least one reference missing a digest. This differs from counting unpinned service rows.

Показывает количество уникальных имён образов, которые хотя бы раз указаны без digest, а не число строк сервисов.

Install Python 3.10 or newer and open a terminal from the repository directory.
Установи Python 3.10 или новее и открой терминал в папке репозитория.

**Windows (PowerShell):**

```powershell
py -3 app.py examples/sample.json --format html --output report.html
py -3 -m unittest discover -s tests -v
```

**Linux and macOS:**

```bash
python3 app.py examples/sample.json --format html --output report.html
python3 -m unittest discover -s tests -v
```

Open report.html in a browser. Открой report.html в браузере. Если Windows не узнаёт команду py, попробуй python.
