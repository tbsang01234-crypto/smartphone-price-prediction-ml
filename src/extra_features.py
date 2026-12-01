"""Comparison, budget recommendations, local model explanation and history."""
import json
import sqlite3
from pathlib import Path
import pandas as pd
import numpy as np

DB = Path(__file__).resolve().parents[1] / 'outputs' / 'prediction_history.sqlite3'
FIELDS = {'ram_gb':'RAM (GB)', 'storage_gb':'Bộ nhớ (GB)', 'battery_mah':'Pin (mAh)', 'camera_mp':'Camera (MP)', 'screen_inch':'Màn hình (inch)', 'cpu_cores':'CPU (số lõi)', 'price_million_vnd':'Giá (triệu VNĐ)'}
WEIGHTS = {'Chơi game': {'ram_gb': .45, 'cpu_cores': .35, 'battery_mah': .2}, 'Chụp ảnh': {'camera_mp': .7, 'storage_gb': .3}, 'Pin lâu': {'battery_mah': .8, 'ram_gb': .2}, 'Cơ bản': {'price_million_vnd': .6, 'battery_mah': .25, 'ram_gb': .15}}

def catalog(df):
    d = df[['brand','model',*FIELDS]].copy()
    for col in FIELDS:
        d[col] = pd.to_numeric(d[col], errors='coerce')
    d = d.replace([np.inf,-np.inf],np.nan).dropna()
    return d[(d[list(FIELDS)] > 0).all(axis=1)].reset_index(drop=True)

def recommend(df, budget, ram, need):
    d = catalog(df)
    eligible = d[(d.price_million_vnd <= budget) & (d.ram_gb >= ram)].copy()
    score = pd.Series(0., index=eligible.index)
    for col, weight in WEIGHTS[need].items():
        lo, hi = d[col].min(), d[col].max()
        norm = (eligible[col]-lo)/(hi-lo) if hi > lo else pd.Series(.5,index=eligible.index)
        score += weight * (1-norm if col == 'price_million_vnd' else norm)
    eligible['Điểm phù hợp'] = (100*score).round(1)
    return eligible.sort_values(['Điểm phù hợp','price_million_vnd'],ascending=[False,True])

def explain(model, specs, reference):
    """One-feature-at-a-time sensitivity, not additive attribution or causality."""
    d = catalog(reference)
    if d.empty: return pd.DataFrame()
    base = float(model.predict(pd.DataFrame([specs]))[0])
    rows=[]
    for col in specs:
        ref = d[col].mode().iloc[0] if col == 'brand' else float(d[col].median())
        alt = dict(specs); alt[col] = ref
        other = float(model.predict(pd.DataFrame([alt]))[0])
        rows.append({'Đặc trưng':FIELDS.get(col,'Hãng'), 'Giá trị nhập':str(specs[col]), 'Giá trị tham chiếu':str(ref), 'Chênh lệch (triệu VNĐ)':round(base-other,4)})
    return pd.DataFrame(rows)

def connect():
    DB.parent.mkdir(parents=True, exist_ok=True)
    conn=sqlite3.connect(DB)
    conn.execute('CREATE TABLE IF NOT EXISTS predictions (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)')
    return conn

def history():
    from contextlib import closing
    with closing(connect()) as c:
        return [json.loads(r[0]) for r in c.execute('SELECT payload FROM predictions ORDER BY id DESC LIMIT 50')]

def save_history(item):
    from contextlib import closing
    with closing(connect()) as c, c:
        c.execute('INSERT INTO predictions(payload) VALUES (?)',(json.dumps(item,ensure_ascii=False,default=str),))
        c.execute('DELETE FROM predictions WHERE id NOT IN (SELECT id FROM predictions ORDER BY id DESC LIMIT 50)')

def clear_history():
    from contextlib import closing
    with closing(connect()) as c, c:
        c.execute('DELETE FROM predictions')
