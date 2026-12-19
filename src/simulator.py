import numpy as np
import pandas as pd

def simulate_spectrum(config: dict, time_steps: int = 120, seed: int = 42) -> tuple[pd.DataFrame, np.ndarray]:
    """
    Simulate a radio telescope dynamic spectrum (waterfall) with thermal noise
    and realistic Radio Frequency Interference (RFI) signals.

    Returns:
    spectrum_df: DataFrame (time_steps x frequency_channels) in dBm
    freqs_mhz: 1D numpy array of channel frequencies in MHz
    """
    rng = np.random.default_rng(seed)

    band = config["frequency_band"]
    start_mhz = float(band["start_mhz"])
    end_mhz = float(band["end_mhz"])
    n_channels = int(band["channels"])

    freqs_mhz = np.linspace(start_mhz, end_mhz, n_channels)
    # 1. Baseline thermal noise floor (~ -110 dBm with slight receiver bandpass roll-off)
    bandpass_shape = -1.5 * ((freqs_mhz - np.mean(freqs_mhz)) / (end_mhz - start_mhz)) ** 2
    noise_floor = -110.0 + bandpass_shape + rng.normal(0.0, 0.8, size=(time_steps, n_channels))
    power_dbm = noise_floor.copy()

    # 2. Inject persistent narrowband RFI (e.g., nearby telecom carrier at ~4950 MHz & ~5020 MHz)
    ch_4950 = np.argmin(np.abs(freqs_mhz - 4950.0))
    power_dbm[:, ch_4950 - 1 : ch_4950 + 2] += rng.uniform(14.0, 18.0, size=(time_steps, 3))
    ch_5020 = np.argmin(np.abs(freqs_mhz - 5020.0))
    power_dbm[:, ch_5020] += rng.uniform(10.0, 14.0, size=time_steps)

    # 3. Inject intermittent burst RFI (e.g., passing radar / microwave link burst)
    burst_times = slice(35, 55)
    ch_4880 = np.argmin(np.abs(freqs_mhz - 4880.0))
    power_dbm[burst_times, ch_4880 - 4 : ch_4880 + 5] += rng.uniform(18.0, 25.0, size=(20, 9))

    # 4. Inject brief broadband impulse spikes across all channels
    impulse_rows = [18, 74, 102]
    power_dbm[impulse_rows, :] += rng.uniform(6.0, 9.0, size=(len(impulse_rows), n_channels))
     
    timestamps = pd.date_range("2026-12-13 00:00:00", periods=time_steps, freq="1min")
    spectrum_df = pd.DataFrame(power_dbm, index=timestamps, columns=np.round(freqs_mhz, 3))
    spectrum_df.index.name = "timestamp"

    return spectrum_df, freqs_mhz
