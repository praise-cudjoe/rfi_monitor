import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

def detect_rfi(spectrum_df: pd.DataFrame, config: dict) -> dict:
    z_thresh = float(config["detection"]["z_score_threshold"])
    contamination = float(config["detection"]["isolation_forest_contamination"])
    values = spectrum_df.to_numpy()
    median = np.median(values)
    mad = np.median(np.abs(values - median)) * 1.4826
    z_scores = (values - median) / (mad if mad > 0 else 1.0)
    z_mask = z_scores > z_thresh
    iso = IsolationForest(contamination=contamination, random_state=42)
    preds = iso.fit_predict(values)
    iso_rows = preds == -1
    occupancy_pct = float(np.mean(z_mask) * 100.0)
    channel_occupancy = pd.Series(np.mean(z_mask, axis=0) * 100.0, index=spectrum_df.columns, name="rfi_occupancy_pct")
    flagged_freqs = channel_occupancy[channel_occupancy > 5.0].index.tolist()
    return {"z_mask": z_mask, "iso_anomaly_timestamps": spectrum_df.index[iso_rows].tolist(), "occupancy_pct": round(occupancy_pct, 2), "channel_occupancy": channel_occupancy, "flagged_frequencies_mhz": flagged_freqs}
