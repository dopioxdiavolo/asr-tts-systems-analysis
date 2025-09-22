# ИНТЕРЕСНЫЕ И СЛОЖНЫЕ SQL-ЗАПРОСЫ ДЛЯ АНАЛИЗА ASR/TTS СИСТЕМ

## 🎯 **Где найти SQL-запросы**

### **1. В файле анализа данных**
**Путь:** `analysis/data_analysis.py`
- Содержит все основные SQL-запросы
- Каждый метод класса `DataAnalyzer` содержит SQL-запрос
- Запросы используют SQLAlchemy для безопасности

### **2. В этом файле**
- Примеры самых интересных и сложных запросов
- Демонстрация связей между таблицами
- Готовые к использованию SQL-коды

---

## 🔥 **ТОП-5 САМЫХ ИНТЕРЕСНЫХ SQL-ЗАПРОСОВ**

### **1. 🏆 Топ системы с лучшими метриками на конкретном бенчмарке**

```sql
-- Найти все системы с WER < 5% на LibriSpeech
SELECT 
    s.название as model_name,
    s.разработчик,
    s.архитектура,
    s.год_первого_релиза,
    sm.значение as wer_value,
    sm.датасет,
    br.ранг,
    b.название as benchmark_name
FROM systems s
JOIN system_metrics sm ON s.id = sm.system_id
LEFT JOIN benchmark_results br ON s.id = br.system_id
LEFT JOIN benchmarks b ON br.benchmark_id = b.id
WHERE sm.метрика_тип = 'WER' 
    AND sm.значение < 5.0
    AND (sm.датасет LIKE '%LibriSpeech%' OR b.датасет LIKE '%LibriSpeech%')
    AND s.год_первого_релиза IS NOT NULL
ORDER BY sm.значение ASC, s.год_первого_релиза DESC;
```

**Что делает:** Находит все системы с WER меньше 5% на LibriSpeech, показывает их архитектуру, разработчика и ранг в бенчмарке.

---

### **2. 🚀 Системы с Transformer архитектурой и их производительность**

```sql
-- Все системы с Transformer архитектурой и их метрики
SELECT 
    s.название as model_name,
    s.разработчик,
    s.архитектура,
    s.количество_скачиваний,
    vt.тип as vocabulary_type,
    fp.назначение as functional_purpose,
    sm.метрика_тип,
    sm.значение,
    sm.датасет
FROM systems s
JOIN system_vocabulary_types svt ON s.id = svt.system_id
JOIN vocabulary_types vt ON svt.vocabulary_type_id = vt.id
JOIN system_functional_purposes sfp ON s.id = sfp.system_id
JOIN functional_purposes fp ON sfp.functional_purpose_id = fp.id
LEFT JOIN system_metrics sm ON s.id = sm.system_id
WHERE s.архитектура LIKE '%transformer%' 
    OR s.архитектура LIKE '%whisper%'
    OR s.архитектура LIKE '%wav2vec%'
ORDER BY s.количество_скачиваний DESC, sm.значение ASC;
```

**Что делает:** Находит все системы с Transformer-подобными архитектурами, показывает их типы словарей, функциональные назначения и метрики производительности.

---

### **3. 📊 Анализ эволюции архитектур по годам**

```sql
-- Эволюция архитектур и их средняя производительность по годам
SELECT 
    s.год_первого_релиза,
    s.архитектура,
    COUNT(*) as systems_count,
    AVG(s.количество_скачиваний) as avg_downloads,
    AVG(CASE WHEN sm.метрика_тип = 'WER' THEN sm.значение END) as avg_wer,
    AVG(CASE WHEN sm.метрика_тип = 'MOS' THEN sm.значение END) as avg_mos,
    MIN(CASE WHEN sm.метрика_тип = 'WER' THEN sm.значение END) as best_wer,
    MAX(CASE WHEN sm.метрика_тип = 'MOS' THEN sm.значение END) as best_mos
FROM systems s
LEFT JOIN system_metrics sm ON s.id = sm.system_id
WHERE s.год_первого_релиза IS NOT NULL
    AND s.год_первого_релиза >= 2015
GROUP BY s.год_первого_релиза, s.архитектура
HAVING COUNT(*) >= 2  -- Только архитектуры с 2+ системами
ORDER BY s.год_первого_релиза DESC, systems_count DESC;
```

**Что делает:** Показывает, как развивались разные архитектуры по годам, их популярность и среднюю производительность.

---

### **4. 🎯 Системы с лучшими метриками по каждому типу словаря**

```sql
-- Лучшие системы для каждого типа словаря
WITH ranked_systems AS (
    SELECT 
        s.название as model_name,
        s.разработчик,
        s.архитектура,
        vt.тип as vocabulary_type,
        sm.метрика_тип,
        sm.значение,
        sm.датасет,
        ROW_NUMBER() OVER (
            PARTITION BY vt.тип, sm.метрика_тип 
            ORDER BY 
                CASE WHEN sm.метрика_тип = 'WER' THEN sm.значение END ASC,
                CASE WHEN sm.метрика_тип = 'MOS' THEN sm.значение END DESC
        ) as rank
    FROM systems s
    JOIN system_vocabulary_types svt ON s.id = svt.system_id
    JOIN vocabulary_types vt ON svt.vocabulary_type_id = vt.id
    JOIN system_metrics sm ON s.id = sm.system_id
    WHERE sm.значение IS NOT NULL
)
SELECT 
    vocabulary_type,
    метрика_тип,
    model_name,
    разработчик,
    архитектура,
    значение,
    датасет
FROM ranked_systems
WHERE rank <= 3  -- Топ-3 для каждого типа
ORDER BY vocabulary_type, метрика_тип, rank;
```

**Что делает:** Находит топ-3 системы для каждого типа словаря (малый, средний, большой) по каждой метрике (WER, MOS).

---

### **5. 🔬 Комплексный анализ производительности с бенчмарками**

```sql
-- Комплексный анализ: системы + метрики + бенчмарки + датасеты
SELECT 
    s.название as model_name,
    s.разработчик,
    s.архитектура,
    s.год_первого_релиза,
    s.количество_скачиваний,
    
    -- Метрики системы
    MAX(CASE WHEN sm.метрика_тип = 'WER' THEN sm.значение END) as best_wer,
    MAX(CASE WHEN sm.метрика_тип = 'MOS' THEN sm.значение END) as best_mos,
    MAX(CASE WHEN sm.метрика_тип = 'BLEU' THEN sm.значение END) as best_bleu,
    
    -- Бенчмарки
    GROUP_CONCAT(DISTINCT b.название) as benchmarks,
    MIN(br.ранг) as best_rank,
    
    -- Типы словарей
    GROUP_CONCAT(DISTINCT vt.тип) as vocabulary_types,
    
    -- Функциональные назначения
    GROUP_CONCAT(DISTINCT fp.назначение) as functional_purposes,
    
    -- Датасеты
    GROUP_CONCAT(DISTINCT sm.датасет) as datasets_used
    
FROM systems s
LEFT JOIN system_metrics sm ON s.id = sm.system_id
LEFT JOIN benchmark_results br ON s.id = br.system_id
LEFT JOIN benchmarks b ON br.benchmark_id = b.id
LEFT JOIN system_vocabulary_types svt ON s.id = svt.system_id
LEFT JOIN vocabulary_types vt ON svt.vocabulary_type_id = vt.id
LEFT JOIN system_functional_purposes sfp ON s.id = sfp.system_id
LEFT JOIN functional_purposes fp ON sfp.functional_purpose_id = fp.id
WHERE s.год_первого_релиза IS NOT NULL
GROUP BY s.id, s.название, s.разработчик, s.архитектура, s.год_первого_релиза, s.количество_скачиваний
HAVING best_wer IS NOT NULL OR best_mos IS NOT NULL
ORDER BY s.количество_скачиваний DESC, best_wer ASC;
```

**Что делает:** Создает полный профиль каждой системы: метрики, бенчмарки, типы словарей, функциональные назначения и используемые датасеты.

---

## 🛠️ **Как использовать эти запросы**

### **1. Через Python (рекомендуется)**
```python
import sys
sys.path.append('database_tools')
from database_config import get_session
from sqlalchemy import text

session = get_session()

# Выполняем запрос
query = text("""
    -- Ваш SQL-запрос здесь
""")

result = session.execute(query).fetchall()
for row in result:
    print(row)
```

### **2. Через SQLite напрямую**
```bash
sqlite3 asr_tts_systems.db
# Затем вставляете SQL-запрос
```

### **3. Через анализатор данных**
```python
from analysis.data_analysis import DataAnalyzer
analyzer = DataAnalyzer()
# Используете готовые методы
```

---

## 📈 **Дополнительные интересные запросы**

### **6. Системы с улучшением производительности по годам**
```sql
-- Системы, которые улучшили WER на том же датасете
SELECT 
    s1.название as old_model,
    s2.название as new_model,
    s1.год_первого_релиза as old_year,
    s2.год_первого_релиза as new_year,
    sm1.значение as old_wer,
    sm2.значение as new_wer,
    (sm1.значение - sm2.значение) as improvement
FROM systems s1
JOIN system_metrics sm1 ON s1.id = sm1.system_id
JOIN systems s2 ON s1.разработчик = s2.разработчик
JOIN system_metrics sm2 ON s2.id = sm2.system_id
WHERE sm1.метрика_тип = 'WER' AND sm2.метрика_тип = 'WER'
    AND sm1.датасет = sm2.датасет
    AND s2.год_первого_релиза > s1.год_первого_релиза
    AND sm2.значение < sm1.значение
ORDER BY improvement DESC;
```

### **7. Анализ лицензий и их влияние на популярность**
```sql
-- Влияние типа лицензии на популярность
SELECT 
    тип_лицензии,
    COUNT(*) as systems_count,
    AVG(количество_скачиваний) as avg_downloads,
    MAX(количество_скачиваний) as max_downloads,
    MIN(количество_скачиваний) as min_downloads,
    AVG(год_первого_релиза) as avg_year
FROM systems
WHERE тип_лицензии IS NOT NULL
GROUP BY тип_лицензии
ORDER BY avg_downloads DESC;
```

### **8. Многоязычные системы и их производительность**
```sql
-- Анализ многоязычных систем
SELECT 
    s.название,
    s.разработчик,
    s.поддерживаемые_языки,
    LENGTH(s.поддерживаемые_языки) - LENGTH(REPLACE(s.поддерживаемые_языки, ',', '')) + 1 as language_count,
    s.количество_скачиваний,
    AVG(sm.значение) as avg_metric
FROM systems s
LEFT JOIN system_metrics sm ON s.id = sm.system_id
WHERE s.поддерживаемые_языки IS NOT NULL
    AND s.поддерживаемые_языки != ''
GROUP BY s.id
HAVING language_count > 1
ORDER BY language_count DESC, s.количество_скачиваний DESC;
```

---

## 🎯 **Заключение**

Эти SQL-запросы демонстрируют:
- **Сложные JOIN'ы** между множественными таблицами
- **Агрегатные функции** с группировкой
- **Оконные функции** для ранжирования
- **Условную логику** в SELECT
- **Подзапросы и CTE** для сложной логики

Все запросы готовы к использованию и показывают реальную мощь реляционных баз данных для анализа сложных данных! 🚀
