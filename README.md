📡 RFI Monitor — Radio Frequency Interference Detection & Station Mapping

A Python telemetry and geospatial pipeline built to simulate, detect, and map radio frequency interference (RFI) affecting the 32-meter radio telescope at the Ghana Radio Astronomy Observatory (GRAO) in Kuntunse, Accra.

📊 Spectrum & Waterfall Visualization
(Update the filename above if your saved plot in outputs/ uses a different name).

🎯 Project Overview
Radio astronomy observations require ultra-quiet electromagnetic environments. Nearby terrestrial transmitters—such as GSM/LTE telecom masts, FM broadcast towers, and point-to-point microwave links—can saturate sensitive observatory receivers.
This pipeline combines digital signal processing (DSP) with geospatial analysis to:
1. Simulate & Ingest Spectrum Data: Generate or load time-frequency power spectral density (PSD) sweeps across astronomical and commercial bands.
2. Detect RFI Spikes: Flag narrowband and broadband interference exceeding dynamic noise-floor thresholds.
3. Map Terrestrial Emitters: Plot nearby communication masts around Accra (Amasaman, Nsawam Road, Pokuase, Medie) relative to the GRAO-01 (Kuntunse) dish on an interactive Folium map.

🗂️ Repository Structure


rfi_monitor/
├── data/
│   └── stations.csv          # Coordinates, frequencies, and power ratings of local emitters & GRAO-01
├── outputs/
│   ├── spectrum_waterfall.png # Time-frequency spectrogram and power profile
│   └── Kuntunse_rfi_map.html           # Interactive geospatial map of stations and interference zones
├── src/
│   ├── simulator.py           # Synthetic RF signal and noise-floor generator
│   ├── detector.py            # Threshold-based RFI peak detection engine
│   └── mapper.py              # Geospatial visualization using GeoPandas & Folium
├── main.py                    # End-to-end execution pipeline
├── requirements.txt           # Python dependencies
└── README.md


⚙️ Installation & Usage
1. Clone the repository
bash
git clone https://github.com/praise-cudjoe/rfi_monitor.git
cd rfi_monitor
Use code with caution.

2. Set up a virtual environment & install dependencies
bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
Use code with caution.

3. Run the pipeline
bash
python3 main.py
Use code with caution.

Generated plots and interactive maps will be saved automatically inside the outputs/ directory.

🛠️ Tech Stack
• Signal & Data Processing: NumPy, SciPy, Pandas
• Geospatial Mapping: GeoPandas, Folium
• Visualization: Matplotlib
• Environment: Python 3 on Ubuntu (WSL2)

🚀 Roadmap
• [ ] Add Free-Space Path Loss (FSPL) attenuation modeling between local masts and GRAO-01
• [ ] Support live IQ data ingestion from RTL-SDR / HackRF hardware
• [ ] Export automated RFI incident logs to JSON/CSV
• [ ] Add frequency-band presets (L-band, C-band, GSM 900/1800, LTE)

👤 Author
Praise Cudjoe — Telecommunications Engineering Student
Built for RF spectrum monitoring and radio astronomy instrumentation practice.
