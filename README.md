# Med-Chem Converter

A medical and chemical unit converter API built with **FastAPI** and **Pydantic**. This application allows you to perform solute-specific concentration conversions (e.g., converting mass concentrations like `mg/dL` to molar concentrations like `mmol/L` using molar mass) and calculate solution osmolality and tonicity using Van 't Hoff factors.

---

## 🚀 Features

- **Concentration Unit Conversion**: Inter-convert between various units (`%`, `‰`, `mol/L`, `mmol/L`, `μmol/L`, `g/L`, `mg/L`, `mg/dL`, and unitless `-`).
- **Osmolality & Tonicity Calculator**: Estimate the osmolality of a solute solution and categorize it as **hypotonic**, **isotonic**, or **hypertonic**.
- **Solute Directory & Search**: Query and search a built-in database of common biochemical substances and medical solutes (e.g., Glucose, NaCl, KCl, Urea, Creatinine, Lactate, etc.).

---

## 🛠️ Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Data Validation**: [Pydantic v2](https://docs.pydantic.dev/)
- **ASGI Server**: [Uvicorn](https://www.uvicorn.org/)
- **CLI Utility**: [Click](https://click.palletsprojects.com/)

---

## 📂 Project Structure

```text
med-chem-converter/
├── data/
│   └── substances.json         # JSON database of solutes (molar mass, Van 't Hoff factors, etc.)
├── src/
│   ├── routers/
│   │   ├── concentration.py    # Unit conversion endpoints
│   │   ├── osmolality.py       # Osmolality and tonicity endpoints
│   │   └── substance.py        # Substance listing and search endpoints
│   ├── schemas/
│   │   ├── concentration.py    # Pydantic schemas and Enums for concentration
│   │   ├── osmolality.py       # Pydantic schemas for osmolality
│   │   └── substance.py        # Pydantic schema representing a Substance
│   └── services/
│       ├── concentration_service.py # Unit conversion business logic
│       ├── osmolality_service.py    # Osmolality estimation business logic
│       └── substance_service.py     # Solute database query logic
├── main.py                     # Application entry point
├── requirements.txt            # Project dependencies
└── README.md                   # Project documentation
```

---

## ⚡ Getting Started

### 1. Prerequisites
Ensure you have Python 3.10+ installed.

### 2. Installation
Clone this repository, navigate to the project directory, and install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Running the Server
Run the FastAPI development server:
```bash
python main.py
```
By default, the API will be available at [http://127.0.0.1:8000](http://127.0.0.1:8000).

### 4. Interactive API Documentation
Once the server is running, you can explore and test the endpoints interactively using Swagger UI:
- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 📡 API Endpoints Reference

### 🔬 Substance Database Endpoints

#### 1. List All Substances
*   **Path**: `GET /substances`
*   **Parameters**:
    *   `limit` (integer, optional): Maximum number of results to return.
    *   `offset` (integer, optional): Number of results to skip (default `0`).
*   **Example Response**:
    ```json
    [
      {
        "id": "glucose",
        "names": ["Glucose", "D-Glucose", "Grape Sugar", "Dextrose"],
        "formula": "C6H12O6",
        "molar_mass": 180.16,
        "density": 1.54,
        "osmotic_coefficient": 1.0,
        "vanthoff_factor": 1
      }
    ]
    ```

#### 2. Get Substance by ID
*   **Path**: `GET /substances/{substance_id}`
*   **Example Request**: `GET /substances/sodium_chloride`
*   **Example Response**:
    ```json
    {
      "id": "sodium_chloride",
      "names": ["Sodium Chloride", "NaCl", "Salt"],
      "formula": "NaCl",
      "molar_mass": 58.44,
      "density": 2.165,
      "osmotic_coefficient": 0.93,
      "vanthoff_factor": 2
    }
    ```

#### 3. Search Substances
*   **Path**: `GET /search`
*   **Parameters**:
    *   `q` (string, required): The search query to match against substance names.
*   **Example Request**: `GET /search?q=nacl`

---

### 🧪 Concentration Conversion Endpoints

#### 1. Get Supported Units
*   **Path**: `GET /concentration/units`
*   **Example Response**:
    ```json
    ["-", "%", "‰", "mmol/l", "umol/l", "mol/l", "mg/l", "g/l", "mg/dl"]
    ```

#### 2. Convert Concentration
*   **Path**: `GET /concentration/convert`
*   **Parameters**:
    *   `substance_id` (string, required): e.g., `glucose`, `sodium_chloride`.
    *   `from_unit` (string, optional): Default `"mmol/l"`.
    *   `to_unit` (string, optional): Default `"mg/dl"`.
    *   `value` (float, optional): Value to convert. Default `5.0`.
*   **Example Request**: `GET /concentration/convert?substance_id=glucose&from_unit=mmol/l&to_unit=mg/dl&value=5.0`
*   **Example Response**:
    ```json
    {
      "result": 90.08,
      "unit": "mg/dl"
    }
    ```

---

### 💧 Osmolality & Tonicity Endpoints

#### 1. Calculate Solution Osmolality and Tonicity
*   **Path**: `GET /osmolality`
*   **Parameters**:
    *   `solution_substance_id` (string, required): ID of the solute.
    *   `concentration_value` (float, required): Value of the solution's concentration.
    *   `concentration_unit` (string, required): Unit of the concentration value (e.g. `g/l`, `mmol/l`).
*   **Example Request**: `GET /osmolality?solution_substance_id=sodium_chloride&concentration_value=9&concentration_unit=g/l`
*   **Example Response**:
    ```json
    {
      "osmolality": 0.3079986310746065,
      "tonicity": "isotonic"
    }
    ```
    *(Note: Under the hood, this converts the solution concentration to mol/L, multiplies it by the Van 't Hoff factor of NaCl (2), and checks against ranges to classify as isotonic (0.250 to 0.310 Osm/L).)*

---

## 🧪 Supported Substances Directory
The local database (`data/substances.json`) currently supports:
*   **Glucose** (`glucose`)
*   **Sodium Chloride** (`sodium_chloride`)
*   **Potassium Chloride** (`potassium_chloride`)
*   **Calcium Chloride** (`calcium_chloride`)
*   **Magnesium Sulfate** (`magnesium_sulfate`)
*   **Sodium Bicarbonate** (`sodium_bicarbonate`)
*   **Urea** (`urea`)
*   **Creatinine** (`creatinine`)
*   **Lactate** (`lactate`)
*   **Ethanol** (`ethanol`)
*   **Mannitol** (`mannitol`)
*   **Sodium Lactate** (`sodium_lactate`)
*   **Potassium Phosphate** (`potassium_phosphate`)
*   **Sodium Phosphate** (`sodium_phosphate`)
*   **Sodium Acetate** (`sodium_acetate`)
*   **Potassium Acetate** (`potassium_acetate`)
*   **Magnesium Chloride** (`magnesium_chloride`)
*   **Calcium Gluconate** (`calcium_gluconate`)
*   **Sodium Citrate** (`sodium_citrate`)
*   **Uric Acid** (`uric_acid`)
*   **Cholesterol** (`cholesterol`)
*   **Bilirubin** (`bilirubin`)
