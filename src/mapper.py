import folium
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def generate_rfi_map(stations_df: pd.DataFrame, config: dict) -> str:
    obs = config["observatory"]
    lat, lon = float(obs["latitude"]), float(obs["longitude"])
    out_path = config["mapping"]["output_map"]
    m = folium.Map(location=[lat, lon], zoom_start=12, tiles="OpenStreetMap")
    for r_km in config["mapping"]["buffer_radii_km"]:
        folium.Circle(location=[lat, lon], radius=float(r_km) * 1000, color="#d9534f", fill=True, fill_opacity=0.08, tooltip=f"{r_km} km RFI Protection Zone").add_to(m)
    for _, row in stations_df.iterrows():
        is_obs = row["type"] == "Observatory"
        color = "blue" if is_obs else "red"
        icon = "star" if is_obs else "signal"
        popup_html = f"<b>{row['name']}</b><br>Type: {row['type']}<br>Freq: {row['frequency_mhz']} MHz<br>Power: {row['power_dbm']} dBm<br>{row['notes']}"
        folium.Marker(location=[row["latitude"], row["longitude"]], popup=popup_html, tooltip=row["name"], icon=folium.Icon(color=color, icon=icon)).add_to(m)
    m.save(out_path)
    return out_path

def plot_waterfall(spectrum_df: pd.DataFrame, detection_res: dict, config: dict) -> str:
    out_path = config["mapping"]["output_plot"]
    freqs = spectrum_df.columns.to_numpy(dtype=float)
    fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
    im = axes[0].imshow(spectrum_df.to_numpy(), aspect="auto", origin="lower", extent=[freqs[0], freqs[-1], 0, len(spectrum_df)], cmap="viridis")
    axes[0].set_title(f"{config['observatory']['name']} - Dynamic Spectrum ({config['frequency_band']['name']})")
    axes[0].set_ylabel("Time (minutes)")
    plt.colorbar(im, ax=axes[0], label="Power (dBm)")
    axes[1].imshow(detection_res["z_mask"], aspect="auto", origin="lower", extent=[freqs[0], freqs[-1], 0, len(spectrum_df)], cmap="Reds")
    axes[1].set_title(f"Detected RFI Mask (Occupancy: {detection_res['occupancy_pct']}%)")
    axes[1].set_xlabel("Frequency (MHz)")
    axes[1].set_ylabel("Time (minutes)")
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path
