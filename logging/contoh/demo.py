from src.py.to_csv_row import to_csv_row
from src.py.to_json_line import to_json_line
from src.py.batch_size import batch_size
from src.py.stats_summary import stats_summary
from src.py.rotate_name import rotate_name
from src.py.timestamp_ms import timestamp_ms
from src.py.dedup import dedup
from src.py.sanitize_key import sanitize_key

if __name__ == "__main__":
    print("Demo Telemetri & Logging Data")
    print('to_csv_row:', callable(to_csv_row))
    print('to_json_line:', callable(to_json_line))
    print('batch_size:', callable(batch_size))
