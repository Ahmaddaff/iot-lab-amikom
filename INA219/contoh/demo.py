from src.py.power_w import power_w
from src.py.current_ma import current_ma
from src.py.mah_remaining import mah_remaining
from src.py.battery_pct import battery_pct
from src.py.energy_wh import energy_wh
from src.py.shunt_current import shunt_current
from src.py.efficiency import efficiency
from src.py.runtime_h import runtime_h

if __name__ == "__main__":
    print("Demo Sensor Arus/Tegangan INA219")
    print('power_w:', callable(power_w))
    print('current_ma:', callable(current_ma))
    print('mah_remaining:', callable(mah_remaining))
