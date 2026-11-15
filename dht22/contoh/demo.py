from src.py.celsius_to_f import celsius_to_f
from src.py.heat_index import heat_index
from src.py.dew_point import dew_point
from src.py.moving_avg import moving_avg
from src.py.clamp import clamp
from src.py.checksum import checksum
from src.py.parse_line import parse_line
from src.py.format_csv import format_csv

if __name__ == "__main__":
    print("Demo Sensor DHT22 (Suhu & Kelembapan)")
    print('celsius_to_f:', callable(celsius_to_f))
    print('heat_index:', callable(heat_index))
    print('dew_point:', callable(dew_point))
