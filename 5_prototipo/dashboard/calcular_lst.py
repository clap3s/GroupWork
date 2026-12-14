#!/usr/bin/env python3
"""BCN Fresca: medias LST por barrio de una única escena Landsat.
Requires internet; no API key. Real observations only; never generates demo values.
"""
import argparse
import csv
import math
from datetime import date
from pathlib import Path

import numpy as np
import requests
import rasterio
from rasterio.features import geometry_mask
from rasterio.warp import transform_geom
from rasterio.windows import Window, from_bounds
from shapely.geometry import box, shape

GEOMETRY = 'https://raw.githubusercontent.com/martgnz/bcn-geodata/master/barris/barris.geojson'
CATALOG = 'https://planetarycomputer.microsoft.com/api/stac/v1/search'
SIGN = 'https://planetarycomputer.microsoft.com/api/sas/v1/sign'


def get_json(url, params=None):
    r = requests.get(url, params=params, timeout=60)
    r.raise_for_status()
    return r.json()


def stats(st, qa, inside):
    """The output grid is 30 m; thermal native resolution ~100 m."""
    total = int(inside.sum())
    valid = inside & (st > 0) & ((qa.astype(np.uint32) & 191) == 0)
    count = int(valid.sum())
    if count < 10 or count / max(1, total) < .25:
        return None, count
    result = float(np.mean(st[valid].astype(np.float64) * .00341802 + 149 - 273.15))
    return round(result, 1), count


def run(day, output):
    features = get_json(GEOMETRY)['features']
    ids = {int(f['properties']['BARRI']) for f in features}
    if len(features) != 73 or ids != set(range(1, 74)):
        raise ValueError('No se han recuperado los 73 límites de barrio originales.')
    extents = [shape(f['geometry']).bounds for f in features]
    bbox = [min(e[0] for e in extents), min(e[1] for e in extents),
            max(e[2] for e in extents), max(e[3] for e in extents)]
    catalog = get_json(CATALOG, {'collections': 'landsat-c2-l2',
        'bbox': ','.join(map(str, bbox)), 'datetime': f'{day}T00:00:00Z/{day}T23:59:59Z', 'limit': 40})
    items = [i for i in catalog.get('features', []) if {'lwir11', 'qa_pixel'} <= set(i.get('assets', {}))
             and i['properties'].get('platform') in ('landsat-8', 'landsat-9')
             and shape(i['geometry']).covers(box(*bbox))]
    if not items:
        raise RuntimeError('No hay una escena Landsat 8/9 que cubra Barcelona en esa fecha. Prueba otro día.')
    item = sorted(items, key=lambda i: (i['properties'].get('eo:cloud_cover') or 0, i['id']))[0]
    hrefs = [get_json(SIGN, {'href': item['assets'][k]['href']})['href'] for k in ('lwir11', 'qa_pixel')]
    print('Escena:', item['id'], item['properties']['datetime'])
    with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR'), rasterio.open(hrefs[0]) as src, rasterio.open(hrefs[1]) as qa_src:
        if src.crs != qa_src.crs or src.transform != qa_src.transform or src.shape != qa_src.shape:
            raise RuntimeError('Las rejillas de temperatura y QA no coinciden.')
        projected = [(f, transform_geom('EPSG:4326', src.crs, f['geometry'])) for f in features]
        e = [shape(g).bounds for _, g in projected]
        bb = (min(a[0] for a in e), min(a[1] for a in e), max(a[2] for a in e), max(a[3] for a in e))
        win = from_bounds(*bb, transform=src.transform)
        x0, y0 = max(0, math.floor(win.col_off)), max(0, math.floor(win.row_off))
        x1 = min(src.width, math.ceil(win.col_off + win.width))
        y1 = min(src.height, math.ceil(win.row_off + win.height))
        window = Window(x0, y0, x1-x0, y1-y0)
        if window.width <= 0 or window.height <= 0 or window.width * window.height > 2_000_000:
            raise RuntimeError('Ventana ráster inválida.')
        st, qa = src.read(1, window=window), qa_src.read(1, window=window)
        tf = src.window_transform(window)
        rows = []
        for f, g in projected:
            mask = geometry_mask([g], out_shape=st.shape, transform=tf, invert=True, all_touched=False)
            value, count = stats(st, qa, mask)
            rows.append({'barrio_id': int(f['properties']['BARRI']), 'barrio': f['properties']['NOM'],
                         'lst_c': value, 'fecha': item['properties']['datetime'],
                         'fuente': 'USGS Landsat C2 L2 / ' + item['id'], 'pixeles_validos': count})
    if not any(r['lst_c'] is not None for r in rows):
        raise RuntimeError('No hay cobertura suficiente de píxeles válidos. No se genera un CSV vacío.')
    with Path(output).open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['barrio_id', 'barrio', 'lst_c', 'fecha', 'fuente', 'pixeles_validos'])
        writer.writeheader(); writer.writerows(sorted(rows, key=lambda r: r['barrio_id']))
    print('CSV escrito:', output, '| barrios con datos:', sum(r['lst_c'] is not None for r in rows))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--date', type=date.fromisoformat, default=date(2019, 7, 6), help='Fecha UTC (AAAA-MM-DD)')
    p.add_argument('--out', default='temperaturas_bcn.csv', help='Ruta del CSV de salida')
    args = p.parse_args()
    run(args.date.isoformat(), args.out)
