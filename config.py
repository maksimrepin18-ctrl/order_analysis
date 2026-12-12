from pathlib import Path 

BASE_DIR = Path(__file__).resolve().parent

RAW_DIR = BASE_DIR / 'data'
EXPORT_DIR = BASE_DIR / 'reports'
LOG_DIR = BASE_DIR / 'logs'

RESULTS_FILENAME = 'summary_report.csv'
LOG_FILENAME = 'errors.log'

REPORT_PATH = EXPORT_DIR / RESULTS_FILENAME
LOG_PATH  = LOG_DIR / LOG_FILENAME

FILTER_COLUMN = 'status'
FILTER_VALUE = 'Delivered'

USEFUL_COLUMNS = ['total_amount', 'status']