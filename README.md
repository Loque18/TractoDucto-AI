# TractoDucto-AI

An AI-powered analysis project for pipeline infrastructure monitoring using meteorological data from Puerto Gaitán, Colombia.

## Project Overview

This project analyzes precipitation and meteorological data from the CARIMAGUA weather station located in Puerto Gaitán, Meta department, Colombia. The data is used for predictive analysis and monitoring of pipeline infrastructure, focusing on critical points identification and environmental risk assessment.

## Features

- **Data Management**: Uses DVC (Data Version Control) for efficient dataset versioning and storage
- **Meteorological Analysis**: Processing of precipitation data from Colombian weather stations
- **Critical Points Detection**: Identification of critical infrastructure points for monitoring
- **Cloud Storage**: Data stored and managed through AWS S3 integration

## Project Structure

```
TractoDucto-AI/
├── data/                           # Data directory (managed by DVC)
│   ├── dataset_final_puerto_gaitan.csv.dvc  # Main dataset (versioned)
│   ├── puerto_gaitan_filtrado.csv   # Filtered Puerto Gaitán data
│   └── puntos_criticos.xlsx        # Critical points data
├── notebooks/                      # Jupyter notebooks
│   └── sample.ipynb               # Sample analysis notebook
├── .dvc/                          # DVC configuration
└── .gitignore                     # Git ignore file
```

## Data Sources

- **Weather Station**: CARIMAGUA (Code: 33035010)
- **Location**: Puerto Gaitán, Meta, Colombia
- **Coordinates**: 4.571298°N, -71.33571°W
- **Hydrographic Zone**: VICHADA
- **Measurements**: Precipitation data (mm) with 10-minute intervals

## Requirements

- Python 3.12.0+
- Jupyter Notebook
- DVC (Data Version Control)
- AWS CLI (for S3 data access)

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd TractoDucto-AI
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt  # Create this file with your dependencies
   ```

3. Configure DVC and AWS credentials:
   ```bash
   dvc remote modify s3remote access_key_id <your-access-key>
   dvc remote modify s3remote secret_access_key <your-secret-key>
   ```

4. Pull data from DVC remote:
   ```bash
   dvc pull
   ```

## Usage

### Data Analysis

1. Start Jupyter notebook:
   ```bash
   jupyter notebook
   ```

2. Open `notebooks/sample.ipynb` to begin analysis

### Data Management

- **Pull latest data**: `dvc pull`
- **Push data changes**: `dvc push`
- **Check data status**: `dvc status`

## Data Format

The precipitation data includes the following columns:
- `CodigoEstacion`: Weather station code
- `CodigoSensor`: Sensor code (240 for precipitation)
- `FechaObservacion`: Observation timestamp
- `ValorObservado`: Measured value (mm)
- `NombreEstacion`: Station name
- `Departamento`: Department (state)
- `Municipio`: Municipality
- `ZonaHidrografica`: Hydrographic zone
- `Latitud`/`Longitud`: GPS coordinates
- `DescripcionSensor`: Sensor description
- `UnidadMedida`: Unit of measurement

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add data files to DVC if needed
5. Submit a pull request

## License

[Specify your license here]

## Contact

[Add contact information]

## Acknowledgments

- Data provided by Colombian meteorological services
- Weather station CARIMAGUA for precipitation measurements
- AWS S3 for data storage infrastructure
