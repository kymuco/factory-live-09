"""Public reading summary."""
from labels import normalize_label
from readings import mean_reading

def summarize(label, values):
    return {"label": normalize_label(label), "mean": mean_reading(values)}
