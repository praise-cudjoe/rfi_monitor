import yaml
import pandas as pd
from src.simulator import simulate_spectrum
from src.detector import detect_rfi
from src.mapper import generate_rfi_map, plot_waterfall

def main():
    with open("config.yaml", "r") as f:
        config = yaml.safe_load(f)
    print(f"=== {config['observatory']['name']} RFI Monitor ===")
    stations_df = pd.read_csv("data/stations.csv")
    print(f"Loaded {len(stations_df)} stations from data/stations.csv")
    spectrum_df, _ = simulate_spectrum(config, time_steps=120)
    print(f"Simulated spectrum: {spectrum_df.shape[0]} time steps x {spectrum_df.shape[1]} channels")
    results = detect_rfi(spectrum_df, config)
    print(f"Overall RFI Occupancy: {results['occupancy_pct']}%")
    print(f"Broadband Anomaly Timestamps: {len(results['iso_anomaly_timestamps'])}")
    print(f"Contaminated Channels (>5% occupancy): {len(results['flagged_frequencies_mhz'])}")
    map_file = generate_rfi_map(stations_df, config)
    plot_file = plot_waterfall(spectrum_df, results, config)
    print(f"Saved interactive map -> {map_file}")
    print(f"Saved waterfall plot -> {plot_file}")

if __name__ == "__main__":
    main()
