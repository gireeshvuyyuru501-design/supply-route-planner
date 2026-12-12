# Warehouse allocation

Choose the cheapest mix of shipments from two warehouses while respecting demand and stock. Costs are linear per unit.

![Dashboard with sample results](screenshot.png)

## Tools

Python 3.11+, Python · Constrained optimization, HTML, CSS and vanilla JavaScript. The included data is synthetic.


## Run locally

From this project directory with an activated virtual environment

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python app.py
```

Visit http://127.0.0.1:8000 and edit the JSON input. Select **Run analysis** to recompute the results, or **Reset** to restore the example. Download the result as JSON.

## Docker

```sh
docker build -t supply-route-planner .
docker run --rm -p 127.0.0.1:8000:8000 supply-route-planner
```

## Reproduce the experiment

The browser posts JSON to `/run`. The local HTTP handler delegates to `engine.run` and returns a summary, measurements and evidence. Each request runs independently. Use synthetic inputs only. This is a local prototype without authentication.

Try changing the sample as in the second unit test

```python
data['stock']=[10,10]
```

The expected condition is `result['metrics']['Shortfall']==80`. Inspect the results alongside the implementation in [engine.py](engine.py).

## License

[MIT](LICENSE)
