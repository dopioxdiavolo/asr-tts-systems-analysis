#!/usr/bin/env python3
"""
Скрипт для запуска визуализации данных ASR/TTS систем
"""

import sys
import os
import matplotlib.pyplot as plt
import pandas as pd

# Добавляем пути к модулям
sys.path.append(os.path.join(os.path.dirname(__file__), 'database_tools'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'analysis'))

def create_simple_visualizations():
    """
    Создает простые визуализации данных
    """
    print("=== СОЗДАНИЕ ВИЗУАЛИЗАЦИЙ ===")
    print()
    
    try:
        # Импортируем анализатор
        from data_analysis import DataAnalyzer
        
        print("✅ Анализатор загружен")
        
        # Создаем анализатор
        analyzer = DataAnalyzer()
        
        # Получаем данные
        print("📊 Получаем данные для визуализации...")
        
        # 1. Обзор систем
        overview = analyzer.get_systems_overview()
        print(f"Всего систем: {overview['total_systems']}")
        
        # 2. Топ разработчики
        top_devs = analyzer.get_top_developers()
        print(f"Найдено {len(top_devs)} разработчиков")
        
        # 3. Архитектуры
        arch_dist = analyzer.get_architecture_distribution()
        print(f"Найдено {len(arch_dist)} архитектур")
        
        # Создаем визуализации
        print()
        print("🎨 Создаем графики...")
        
        # График 1: Распределение по разработчикам
        if top_devs:
            plt.figure(figsize=(10, 6))
            developers = [dev['developer'] for dev in top_devs]
            system_counts = [dev['system_count'] for dev in top_devs]
            
            plt.bar(developers, system_counts, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])
            plt.title('Количество систем по разработчикам', fontsize=16, fontweight='bold')
            plt.xlabel('Разработчик', fontsize=12)
            plt.ylabel('Количество систем', fontsize=12)
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.savefig('developers_distribution.png', dpi=300, bbox_inches='tight')
            print("✅ График сохранен: developers_distribution.png")
            plt.close()
        
        # График 2: Распределение по архитектурам
        if arch_dist:
            plt.figure(figsize=(10, 6))
            architectures = [arch['architecture'] for arch in arch_dist]
            counts = [arch['count'] for arch in arch_dist]
            avg_downloads = [arch['avg_downloads'] for arch in arch_dist]
            
            # Создаем scatter plot
            plt.scatter(architectures, avg_downloads, s=[c*100 for c in counts], 
                       c=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'], alpha=0.7)
            
            # Добавляем подписи
            for i, arch in enumerate(architectures):
                plt.annotate(f'{arch}\n({counts[i]} систем)', 
                           (architectures[i], avg_downloads[i]),
                           ha='center', va='bottom', fontsize=10)
            
            plt.title('Архитектуры: количество систем vs средние скачивания', 
                     fontsize=16, fontweight='bold')
            plt.xlabel('Архитектура', fontsize=12)
            plt.ylabel('Средние скачивания', fontsize=12)
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.savefig('architectures_analysis.png', dpi=300, bbox_inches='tight')
            print("✅ График сохранен: architectures_analysis.png")
            plt.close()
        
        # График 3: Скачивания по годам
        yearly_trends = analyzer.get_yearly_trends()
        if yearly_trends:
            plt.figure(figsize=(12, 6))
            years = [trend['year'] for trend in yearly_trends]
            systems_count = [trend['systems_count'] for trend in yearly_trends]
            avg_downloads = [trend['avg_downloads'] for trend in yearly_trends]
            
            # Двойная ось Y
            fig, ax1 = plt.subplots(figsize=(12, 6))
            
            color1 = '#FF6B6B'
            ax1.set_xlabel('Год', fontsize=12)
            ax1.set_ylabel('Количество систем', color=color1, fontsize=12)
            line1 = ax1.plot(years, systems_count, color=color1, marker='o', linewidth=2, markersize=8)
            ax1.tick_params(axis='y', labelcolor=color1)
            
            ax2 = ax1.twinx()
            color2 = '#4ECDC4'
            ax2.set_ylabel('Средние скачивания', color=color2, fontsize=12)
            line2 = ax2.plot(years, avg_downloads, color=color2, marker='s', linewidth=2, markersize=8)
            ax2.tick_params(axis='y', labelcolor=color2)
            
            plt.title('Тренды по годам: количество систем и средние скачивания', 
                     fontsize=16, fontweight='bold')
            plt.tight_layout()
            plt.savefig('yearly_trends.png', dpi=300, bbox_inches='tight')
            print("✅ График сохранен: yearly_trends.png")
            plt.close()
        
        # Создаем сводную таблицу
        print()
        print("📋 Создаем сводную таблицу...")
        
        # Собираем данные для таблицы
        summary_data = []
        for dev in top_devs:
            for arch in arch_dist:
                summary_data.append({
                    'Разработчик': dev['developer'],
                    'Архитектура': arch['architecture'],
                    'Систем': dev['system_count'],
                    'Скачивания': dev['total_downloads']
                })
        
        if summary_data:
            df = pd.DataFrame(summary_data)
            df.to_csv('summary_table.csv', index=False, encoding='utf-8')
            print("✅ Таблица сохранена: summary_table.csv")
        
        print()
        print("🎯 Визуализация завершена!")
        print("📁 Созданные файлы:")
        print("  - developers_distribution.png")
        print("  - architectures_analysis.png") 
        print("  - yearly_trends.png")
        print("  - summary_table.csv")
        
    except ImportError as e:
        print(f"❌ Ошибка импорта: {e}")
        print("Установите необходимые библиотеки:")
        print("pip install matplotlib seaborn pandas")
        return 1
        
    except Exception as e:
        print(f"❌ Ошибка при создании визуализации: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = create_simple_visualizations()
    sys.exit(exit_code)
