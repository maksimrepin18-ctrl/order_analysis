import logging
import pandas as pd
from pathlib import Path

import config

class OrderAnalyzer:
    def __init__(self, raw_dir=config.RAW_DIR, log_path=config.LOG_PATH, report_path=config.REPORT_PATH):

        self.raw_dir = raw_dir
        self.log_path = log_path
        self.report_path = report_path

        self.processed_count = 0
        self.errors_count = 0

        self.list_progress = []

        self.log_path.parent.mkdir(parents=True, exist_ok=True)

        logging.basicConfig(filename=self.log_path, level=logging.ERROR, filemode='a', format='%(asctime)s %(message)s')

    def load_csv(self, file_path):

        try:
            df = pd.read_csv(file_path, usecols=config.USEFUL_COLUMNS)
            df['total_amount'] = pd.to_numeric(df['total_amount'], errors='raise')
            return df
        except (ValueError, pd.errors.EmptyDataError, pd.errors.ParserError) as e:
            logging.error(f'Файл {file_path} Ошибка: {e}')
            self.errors_count += 1
            return None

    def filter_table(self, table):
        
        return table[table[config.FILTER_COLUMN] == config.FILTER_VALUE]

    def metric_calculation(self, filter_table):

        return {'Общая сумма продаж': filter_table['total_amount'].sum(), 
                'Средняя сумма продаж': filter_table['total_amount'].mean(), 
                'Кол-во продаж': len(filter_table)
                }
        
    def master(self, file_path):

        path = self.load_csv(file_path)

        if path is None:
            return 
                
        self.processed_count += 1

        filter_table = self.filter_table(path)

        metric= self.metric_calculation(filter_table)
        metric['Имя файла'] = file_path.name
        self.list_progress.append(metric)

    def process_all(self):
        for file_path in sorted(self.raw_dir.glob('*.csv')):
            self.master(file_path)
        self.save_report()

    def save_report(self):
        self.report_path.parent.mkdir(parents=True, exist_ok=True)
        report = pd.DataFrame(self.list_progress)
        report.to_csv(self.report_path, index=False)




    