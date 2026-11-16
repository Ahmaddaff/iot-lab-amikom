from src.py.pressure_to_alt import pressure_to_alt
from src.py.alt_to_pressure import alt_to_pressure
from src.py.pa_to_hpa import pa_to_hpa
from src.py.hpa_to_pa import hpa_to_pa
from src.py.pressure_trend import pressure_trend
from src.py.sea_level_correction import sea_level_correction
from src.py.median import median
from src.py.outlier_reject import outlier_reject

if __name__ == "__main__":
    print("Demo Sensor Tekanan BMP280")
    print('pressure_to_alt:', callable(pressure_to_alt))
    print('alt_to_pressure:', callable(alt_to_pressure))
    print('pa_to_hpa:', callable(pa_to_hpa))
