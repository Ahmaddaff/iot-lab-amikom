from src.py.char_width import char_width
from src.py.fits_line import fits_line
from src.py.truncate import truncate
from src.py.progress_blocks import progress_blocks
from src.py.center_x import center_x
from src.py.page_count import page_count
from src.py.page_slice import page_slice
from src.py.battery_icon import battery_icon

if __name__ == "__main__":
    print("Demo OLED SSD1306 & UI Mini")
    print('char_width:', callable(char_width))
    print('fits_line:', callable(fits_line))
    print('truncate:', callable(truncate))
