#!/usr/bin/env python3
"""
Скрипт для запуска анализа данных ASR/TTS систем
"""

import sys
import os

# Добавляем пути к модулям
sys.path.append(os.path.join(os.path.dirname(__file__), 'database_tools'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'analysis'))

def main():
    """
    Основная функция для запуска анализа
    """
    print("=== ЗАПУСК АНАЛИЗА ДАННЫХ ASR/TTS СИСТЕМ ===")
    print()
    
    try:
        # Импортируем анализатор
        from data_analysis import DataAnalyzer
        
        print("✅ Анализатор загружен успешно")
        print()
        
        # Создаем анализатор
        analyzer = DataAnalyzer()
        print("✅ Анализатор создан")
        print()
        
        # Запускаем анализ
        print("🔍 Запускаем анализ...")
        results = analyzer.run_full_analysis()
        
        print()
        print("✅ Анализ завершен успешно!")
        print()
        
        # Показываем основные результаты
        print("📊 ОСНОВНЫЕ РЕЗУЛЬТАТЫ:")
        print("=" * 50)
        
        overview = results['overview']
        print(f"Всего систем: {overview['total_systems']}")
        print(f"Уникальных разработчиков: {overview['unique_developers']}")
        print(f"Средние скачивания: {overview['avg_downloads']:,.0f}")
        print(f"Годы: {overview['earliest_year']} - {overview['latest_year']}")
        print()
        
        print("🏆 ТОП РАЗРАБОТЧИКИ:")
        for i, dev in enumerate(results['top_developers'][:5], 1):
            print(f"{i}. {dev['developer']}: {dev['system_count']} систем, {dev['total_downloads']:,} скачиваний")
        print()
        
        print("🏗️ АРХИТЕКТУРЫ:")
        for arch in results['architecture_distribution'][:5]:
            print(f"- {arch['architecture']}: {arch['count']} систем, {arch['avg_downloads']:,.0f} средние скачивания")
        print()
        
        # Проверяем наличие метрик
        wer_data = results['wer_vs_year']
        mos_data = results['mos_vs_year']
        
        if wer_data:
            print("📈 АНАЛИЗ WER:")
            print(f"Найдено {len(wer_data)} записей WER")
        else:
            print("📈 АНАЛИЗ WER: Данные не найдены")
            
        if mos_data:
            print("📈 АНАЛИЗ MOS:")
            print(f"Найдено {len(mos_data)} записей MOS")
        else:
            print("📈 АНАЛИЗ MOS: Данные не найдены")
        
        print()
        print("🎯 Анализ готов! Можно использовать результаты для визуализации.")
        
    except ImportError as e:
        print(f"❌ Ошибка импорта: {e}")
        print("Проверьте, что все модули установлены и пути настроены правильно.")
        return 1
        
    except Exception as e:
        print(f"❌ Ошибка при выполнении анализа: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)