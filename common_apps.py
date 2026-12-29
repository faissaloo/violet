"""Common applications beyond the local launcher inventory. Each row owns one model."""
from pathlib import Path
import csv

labels={}
lookups={}
with Path(__file__).with_name('common_apps.txt').open(encoding='utf8') as f:
    for model,title,keys in csv.reader(f,delimiter='|'):
        if model in labels:raise ValueError(model)
        labels[model]=title
        for name in [model,*keys.split(),title]:
            if lookups.setdefault(name,model)!=model:raise ValueError(name)
