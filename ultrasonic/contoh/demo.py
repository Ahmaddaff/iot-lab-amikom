from src.py.sound_speed import sound_speed
from src.py.pulse_to_cm import pulse_to_cm
from src.py.cm_to_pulse import cm_to_pulse
from src.py.median_filter import median_filter
from src.py.in_range import in_range
from src.py.distance_delta import distance_delta
from src.py.clamp_distance import clamp_distance
from src.py.volume_box import volume_box

if __name__ == "__main__":
    print("Demo Sensor Ultrasonik HC-SR04")
    print('sound_speed:', callable(sound_speed))
    print('pulse_to_cm:', callable(pulse_to_cm))
    print('cm_to_pulse:', callable(cm_to_pulse))
