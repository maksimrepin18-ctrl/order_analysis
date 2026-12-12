from src.analyzer import OrderAnalyzer

def main():
    analyzer = OrderAnalyzer()
    analyzer.process_all()
    print(f'Обработано файлов: {analyzer.processed_count}')
    print(f'Файлов с ошибками: {analyzer.errors_count}')


if __name__ == '__main__':
    main()