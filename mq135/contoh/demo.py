from src.py.adc_to_volt import adc_to_volt
from src.py.rs_from_volt import rs_from_volt
from src.py.ppm_co2 import ppm_co2
from src.py.air_quality import air_quality
from src.py.warmup_remaining import warmup_remaining
from src.py.avg_ppm import avg_ppm
from src.py.peak_ppm import peak_ppm
from src.py.calibrate_ro import calibrate_ro

if __name__ == "__main__":
    print("Demo Sensor Gas MQ-135")
    print('adc_to_volt:', callable(adc_to_volt))
    print('rs_from_volt:', callable(rs_from_volt))
    print('ppm_co2:', callable(ppm_co2))
