#!/usr/bin/env python3
"""
Простая визуализация данных ASR/TTS систем
"""

import sys
import os
import matplotlib.pyplot as plt
import pandas as pd

# Добавляем пути к модулям
sys.path.append(os.path.join(os.path.dirname(__file__), 'database_tools'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'analysis'))

def create_visualizations():
    """
    Создает простые визуализации
    """
    print("=== СОЗДАНИЕ ВИЗУАЛИЗАЦИЙ ===")
    print()
    
    try:
        from data_analysis import DataAnalyzer
        
        analyzer = DataAnalyzer()
        
        # Получаем данные
        print("📊 Получаем данные...")
        top_devs = analyzer.get_top_developers()
        arch_dist = analyzer.get_architecture_distribution()
        yearly_trends = analyzer.get_yearly_trends()
        
        print(f"Разработчиков: {len(top_devs)}")
        print(f"Архитектур: {len(arch_dist)}")
        print(f"Годов: {len(yearly_trends)}")
        
        # График 1: Разработчики
        if top_devs:
            plt.figure(figsize=(10, 6))
            developers = [dev['developer'] for dev in top_devs]
            system_counts = [dev['system_count'] for dev in top_devs]
            
            bars = plt.bar(developers, system_counts, color=['#FF6B6B', '#4ECDC4'])
            plt.title('Количество систем по разработчикам', fontsize=16, fontweight='bold')
            plt.xlabel('Разработчик', fontsize=12)
            plt.ylabel('Количество систем', fontsize=12)
            
            # Добавляем значения на столбцы
            for bar, count in zip(bars, system_counts):
                plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01, 
                        str(count), ha='center', va='bottom', fontweight='bold')
            
            plt.tight_layout()
            plt.savefig('developers_distribution.png', dpi=300, bbox_inches='tight')
            print("✅ График сохранен: developers_distribution.png")
            plt.close()
        
        # График 2: Архитектуры
        if arch_dist:
            plt.figure(figsize=(10, 6))
            architectures = [arch['architecture'] for arch in arch_dist]
            avg_downloads = [arch['avg_downloads'] for arch in arch_dist]
            
            bars = plt.bar(architectures, avg_downloads, color=['#45B7D1', '#96CEB4'])
            plt.title('Средние скачивания по архитектурам', fontsize=16, fontweight='bold')
            plt.xlabel('Архитектура', fontsize=12)
            plt.ylabel('Средние скачивания', fontsize=12)
            
            # Добавляем значения на столбцы
            for bar, downloads in zip(bars, avg_downloads):
                plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10000, 
                        f'{downloads:,.0f}', ha='center', va='bottom', fontweight='bold')
            
            plt.tight_layout()
            plt.savefig('architectures_downloads.png', dpi=300, bbox_inches='tight')
            print("✅ График сохранен: architectures_downloads.png")
            plt.close()
        
        # График 3: Тренды по годам
        if yearly_trends:
            plt.figure(figsize=(12, 6))
            years = [trend['year'] for trend in yearly_trends]
            systems_count = [trend['systems_count'] for trend in yearly_trends]
            
            plt.plot(years, systems_count, marker='o', linewidth=3, markersize=10, color='#FF6B6B')
            plt.title('Количество систем по годам', fontsize=16, fontweight='bold')
            plt.xlabel('Год', fontsize=12)
            plt.ylabel('Количество систем', fontsize=12)
            plt.grid(True, alpha=0.3)
            
            # Добавляем значения на точки
            for year, count in zip(years, systems_count):
                plt.text(year, count + 0.05, str(count), ha='center', va='bottom', 
                        fontweight='bold', fontsize=12)
            
            plt.tight_layout()
            plt.savefig('yearly_trends.png', dpi=300, bbox_inches='tight')
            print("✅ График сохранен: yearly_trends.png")
            plt.close()
        
        # Создаем сводную таблицу
        print()
        print("📋 Создаем сводную таблицу...")
        
        summary_data = []
        for dev in top_devs:
            summary_data.append({
                'Разработчик': dev['developer'],
                'Количество систем': dev['system_count'],
                'Общие скачивания': dev['total_downloads'],
                'Средние скачивания': dev['avg_downloads']
            })
        
        if summary_data:
            df = pd.DataFrame(summary_data)
            df.to_csv('developers_summary.csv', index=False, encoding='utf-8')
            print("✅ Таблица сохранена: developers_summary.csv")
        
        # Таблица архитектур
        arch_data = []
        for arch in arch_dist:
            arch_data.append({
                'Архитектура': arch['architecture'],
                'Количество систем': arch['count'],
                'Средние скачивания': arch['avg_downloads']
            })
        
        if arch_data:
            df_arch = pd.DataFrame(arch_data)
            df_arch.to_csv('architectures_summary.csv', index=False, encoding='utf-8')
            print("✅ Таблица сохранена: architectures_summary.csv")
        
        print()
        print("🎯 Визуализация завершена!")
        print("📁 Созданные файлы:")
        print("  - developers_distribution.png")
        print("  - architectures_downloads.png")
        print("  - yearly_trends.png")
        print("  - developers_summary.csv")
        print("  - architectures_summary.csv")
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = create_visualizations()
    sys.exit(exit_code)
