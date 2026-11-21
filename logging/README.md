# Telemetri & Logging Data

Format JSON/CSV, buffering, rotasi, dan ringkasan statistik.

## Modul

- `to_csv_row` — Baris CSV dari Dict
- `to_json_line` — JSONL Satu Baris
- `batch_size` — Ukuran Batch
- `stats_summary` — Ringkasan min/max/avg
- `rotate_name` — Nama File Rotasi
- `timestamp_ms` — Format Waktu ms
- `dedup` — Hapus Duplikat Berurutan
- `sanitize_key` — Bersihkan Kunci
