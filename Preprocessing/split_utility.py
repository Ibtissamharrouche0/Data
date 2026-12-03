#!/usr/bin/env python3
"""
Split utility — 80/20 for all 3 datasets
"""

import os
import pandas as pd

SEED = 42

DATASETS = {
    "NELL": {
        "original_path": "/path/to/Nell/processed/global_kg_public_wo_sensitive.tsv",
        "has_header"   : False,
        "split_dir"    : "/path/to/Nell/split",
    },
    "FreeBase": {
        "original_path": "/path/to/FB15/SplitsSens_multi/global_kg_public_wo_sensitive.tsv",
        "has_header"   : False,
        "split_dir"    : "/path/to/FB15/split",
    },
    "HealthKG": {
        "original_path": "/path/to/Health_KG/processed/global_kg_public.tsv",
        "has_header"   : True,
        "split_dir"    : "/path/to/Health_KG/split",
    },
}

for ds_name, cfg in DATASETS.items():
    print(f"\n{'='*50}")
    print(f"  {ds_name}")
    print(f"{'='*50}")

    train_path = os.path.join(cfg["split_dir"], "train_80.tsv")
    test_path  = os.path.join(cfg["split_dir"], "test_20.tsv")

    if os.path.exists(train_path) and os.path.exists(test_path):
        print(f"  [SKIP] split already exists"); continue

    os.makedirs(cfg["split_dir"], exist_ok=True)

    df = pd.read_csv(cfg["original_path"], sep="\t",
                     header=0 if cfg["has_header"] else None,
                     names=["h","r","t"], dtype=str,
                     low_memory=False).dropna()
    df.columns = ["h","r","t"]
    print(f"  Loaded {len(df):,} triples")

    df = df.sample(frac=1, random_state=SEED).reset_index(drop=True)

    n     = len(df)
    train = df.iloc[:int(0.8 * n)]
    test  = df.iloc[int(0.8 * n):]

    train.to_csv(train_path, sep="\t", index=False, header=False)
    test.to_csv(test_path,   sep="\t", index=False, header=False)

    print(f"  Train: {len(train):,} → {train_path}")
    print(f"  Test : {len(test):,}  → {test_path}")

print("\nALL DONE ")