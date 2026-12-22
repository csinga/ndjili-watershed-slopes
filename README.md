# Slopes in the N’djili watershed

Kinshasa, DR Congo · Terrain analysis

The rivers of Matete, N’djili and Tshangu connect a varied landscape across several municipalities.

The map overlays waterways and administrative boundaries on a terrain surface. I use it to examine steep ground around Kisenso in relation to the river network. The independent example derives percent slope from elevations on a regular grid. Soil, rainfall and drainage data would also be needed to estimate erosion.

[![Terrain classes, municipal boundaries and rivers near Matete, Kisenso and N’djili](https://csinga.github.io/previews/ndjili.jpg)](https://csinga.github.io/media/ndjili.jpg)

[Portfolio study](https://csinga.github.io/projects/ndjili/) · [Plate 1](https://csinga.github.io/media/ndjili.jpg)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

The three interior columns have slopes of 10%, 25% and 40%. The first and last columns have no complete neighborhood.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python slope.py
python slope.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](slope.py) · [Tests](test_slope.py)

## How it works

Use elevation in metres and a square projected grid with horizontal dimensions in metres. A Horn 3 by 3 stencil weights the central row and column twice when approximating slopes in x and y. Combine the gradients, multiply by 100 and summarize the percent slopes at valid center cells.

## Interpretation and limits

The border and windows containing a null elevation remain uncomputed. Supply a one-cell halo around your study area. Percent slope is different from degrees. The cutoff is a demonstration value.

Author · Cedric Singa
