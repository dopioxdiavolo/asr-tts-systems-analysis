-- Интересные SQL-запросы для ASR/TTS систем

-- 1. Все системы с их характеристиками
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

-- 2. Системы с типами словарей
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

-- 3. Системы с функциональными назначениями
.headers on
.mode column
SELECT 
    s.название as 'Модель',
    s.архитектура as 'Архитектура',
    fp.назначение as 'Назначение',
    fp.описание as 'Описание'
FROM systems s
JOIN system_functional_purposes sfp ON s.id = sfp.system_id
JOIN functional_purposes fp ON sfp.functional_purpose_id = fp.id
ORDER BY s.количество_скачиваний DESC;

-- 4. Полный профиль систем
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

-- 5. Статистика по разработчикам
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

-- 6. Статистика по архитектурам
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

-- 7. Системы по годам
.headers on
.mode column
SELECT 
    год_первого_релиза as 'Год',
    COUNT(*) as 'Количество систем',
    AVG(количество_скачиваний) as 'Средние скачивания',
    GROUP_CONCAT(название, ', ') as 'Системы'
FROM systems
WHERE год_первого_релиза IS NOT NULL
GROUP BY год_первого_релиза
ORDER BY год_первого_релиза DESC;

-- 8. Топ системы по скачиваниям
.headers on
.mode column
SELECT 
    название as 'Модель',
    разработчик as 'Разработчик',
    архитектура as 'Архитектура',
    количество_скачиваний as 'Скачивания',
    год_первого_релиза as 'Год'
FROM systems
ORDER BY количество_скачиваний DESC
LIMIT 10;

-- 9. Справочники
.headers on
.mode column
SELECT 'Типы словарей' as 'Справочник', тип as 'Значение', описание as 'Описание' FROM vocabulary_types
UNION ALL
SELECT 'Функциональные назначения' as 'Справочник', назначение as 'Значение', описание as 'Описание' FROM functional_purposes;

-- 10. Связи между таблицами
.headers on
.mode column
SELECT 
    'system_vocabulary_types' as 'Таблица связи',
    COUNT(*) as 'Количество связей'
FROM system_vocabulary_types
UNION ALL
SELECT 
    'system_functional_purposes' as 'Таблица связи',
    COUNT(*) as 'Количество связей'
FROM system_functional_purposes;
