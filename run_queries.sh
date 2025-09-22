#!/bin/bash

# Скрипт для запуска интересных SQL-запросов

echo "=== ИНТЕРЕСНЫЕ SQL-ЗАПРОСЫ ДЛЯ ASR/TTS СИСТЕМ ==="
echo

# Проверяем наличие базы данных
if [ ! -f "asr_tts_systems.db" ]; then
    echo "❌ База данных asr_tts_systems.db не найдена!"
    echo "Сначала создайте базу данных и загрузите данные."
    exit 1
fi

echo "📊 База данных найдена. Запускаем запросы..."
echo

# Запрос 1: Все системы
echo "🔍 ЗАПРОС 1: Все системы"
echo "========================"
sqlite3 asr_tts_systems.db "
.headers on
.mode column
SELECT 
    название as 'Модель',
    разработчик as 'Разработчик',
    архитектура as 'Архитектура',
    количество_скачиваний as 'Скачивания',
    год_первого_релиза as 'Год'
FROM systems
ORDER BY количество_скачиваний DESC;
"
echo

# Запрос 2: Системы с типами словарей
echo "🔍 ЗАПРОС 2: Системы с типами словарей"
echo "======================================"
sqlite3 asr_tts_systems.db "
.headers on
.mode column
SELECT 
    s.название as 'Модель',
    s.разработчик as 'Разработчик',
    vt.тип as 'Тип словаря',
    vt.описание as 'Описание'
FROM systems s
JOIN system_vocabulary_types svt ON s.id = svt.system_id
JOIN vocabulary_types vt ON svt.vocabulary_type_id = vt.id
ORDER BY s.количество_скачиваний DESC;
"
echo

# Запрос 3: Статистика по разработчикам
echo "🔍 ЗАПРОС 3: Статистика по разработчикам"
echo "========================================"
sqlite3 asr_tts_systems.db "
.headers on
.mode column
SELECT 
    разработчик as 'Разработчик',
    COUNT(*) as 'Количество систем',
    AVG(количество_скачиваний) as 'Средние скачивания',
    SUM(количество_скачиваний) as 'Общие скачивания'
FROM systems
WHERE разработчик IS NOT NULL
GROUP BY разработчик
ORDER BY COUNT(*) DESC, SUM(количество_скачиваний) DESC;
"
echo

# Запрос 4: Статистика по архитектурам
echo "🔍 ЗАПРОС 4: Статистика по архитектурам"
echo "======================================"
sqlite3 asr_tts_systems.db "
.headers on
.mode column
SELECT 
    архитектура as 'Архитектура',
    COUNT(*) as 'Количество систем',
    AVG(количество_скачиваний) as 'Средние скачивания',
    MIN(год_первого_релиза) as 'Первый год',
    MAX(год_первого_релиза) as 'Последний год'
FROM systems
WHERE архитектура IS NOT NULL
GROUP BY архитектура
ORDER BY COUNT(*) DESC;
"
echo

# Запрос 5: Полный профиль систем
echo "🔍 ЗАПРОС 5: Полный профиль систем"
echo "================================="
sqlite3 asr_tts_systems.db "
.headers on
.mode column
SELECT 
    s.название as 'Модель',
    s.разработчик as 'Разработчик',
    s.архитектура as 'Архитектура',
    s.количество_скачиваний as 'Скачивания',
    s.год_первого_релиза as 'Год',
    GROUP_CONCAT(DISTINCT vt.тип) as 'Типы словарей',
    GROUP_CONCAT(DISTINCT fp.назначение) as 'Назначения'
FROM systems s
LEFT JOIN system_vocabulary_types svt ON s.id = svt.system_id
LEFT JOIN vocabulary_types vt ON svt.vocabulary_type_id = vt.id
LEFT JOIN system_functional_purposes sfp ON s.id = sfp.system_id
LEFT JOIN functional_purposes fp ON sfp.functional_purpose_id = fp.id
GROUP BY s.id, s.название, s.разработчик, s.архитектура, s.количество_скачиваний, s.год_первого_релиза
ORDER BY s.количество_скачиваний DESC;
"
echo

echo "✅ Все запросы выполнены успешно!"
echo "📁 Для запуска отдельных запросов используйте:"
echo "   sqlite3 asr_tts_systems.db < interesting_queries.sql"
echo "   или"
echo "   sqlite3 asr_tts_systems.db"
echo "   .read interesting_queries.sql"
