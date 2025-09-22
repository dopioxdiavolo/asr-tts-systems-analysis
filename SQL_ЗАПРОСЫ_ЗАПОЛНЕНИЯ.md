# SQL-ЗАПРОСЫ ДЛЯ ЗАПОЛНЕНИЯ ТАБЛИЦ

## 📋 **Справочные данные (обязательные для заполнения)**

### **1. Типы словарей**
```sql
-- Заполнение таблицы vocabulary_types
INSERT INTO vocabulary_types (тип, описание, диапазон_слов) VALUES
('малый', 'Системы с ограниченным словарем', 'до 1000 слов'),
('средний', 'Системы со средним словарем', '1000-10000 слов'),
('большой (LVCSR)', 'Large Vocabulary Continuous Speech Recognition', '10000+ слов');
```

### **2. Функциональные назначения**
```sql
-- Заполнение таблицы functional_purposes
INSERT INTO functional_purposes (назначение, описание) VALUES
('командная', 'Распознавание голосовых команд'),
('диктовка', 'Преобразование речи в текст для диктовки'),
('понимание (SLU)', 'Spoken Language Understanding - понимание смысла речи'),
('диалоговая', 'Диалоговые системы и чат-боты');
```

---

## 🤖 **Примеры заполнения основных таблиц**

### **3. Системы (основная таблица)**
```sql
-- Пример заполнения таблицы systems
INSERT INTO systems (
    название, 
    разработчик, 
    год_первого_релиза, 
    описание, 
    ссылка_на_источник, 
    тип_лицензии, 
    архитектура, 
    поддерживаемые_языки, 
    количество_скачиваний,
    дата_создания,
    дата_обновления
) VALUES 
(
    'openai/whisper-large-v3',
    'OpenAI',
    2022,
    'Large-scale multilingual speech recognition model',
    'https://huggingface.co/openai/whisper-large-v3',
    'MIT',
    'whisper',
    'en,ru,es,fr,de,it,pt,pl,tr,uk,cs,ar,zh,ja,ko',
    1000000,
    CURRENT_TIMESTAMP,
    CURRENT_TIMESTAMP
),
(
    'microsoft/speecht5_tts',
    'Microsoft',
    2021,
    'Text-to-speech synthesis model',
    'https://huggingface.co/microsoft/speecht5_tts',
    'MIT',
    'speecht5',
    'en',
    500000,
    CURRENT_TIMESTAMP,
    CURRENT_TIMESTAMP
);
```

### **4. Связи систем с типами словарей**
```sql
-- Связываем системы с типами словарей
INSERT INTO system_vocabulary_types (system_id, vocabulary_type_id) VALUES
-- Whisper -> большой (LVCSR)
(1, 3),
-- SpeechT5 -> средний
(2, 2);
```

### **5. Связи систем с функциональными назначениями**
```sql
-- Связываем системы с функциональными назначениями
INSERT INTO system_functional_purposes (system_id, functional_purpose_id) VALUES
-- Whisper -> диктовка
(1, 2),
-- SpeechT5 -> диалоговая
(2, 4);
```

### **6. Метрики систем**
```sql
-- Заполнение метрик производительности
INSERT INTO system_metrics (
    system_id, 
    метрика_тип, 
    значение, 
    датасет, 
    описание
) VALUES 
-- Whisper метрики
(1, 'WER', 2.7, 'LibriSpeech test-clean', 'Word Error Rate на LibriSpeech'),
(1, 'WER', 4.1, 'LibriSpeech test-other', 'Word Error Rate на LibriSpeech other'),
(1, 'BLEU', 85.2, 'Common Voice', 'BLEU score на Common Voice'),
-- SpeechT5 метрики
(2, 'MOS', 4.2, 'LJSpeech', 'Mean Opinion Score на LJSpeech'),
(2, 'MOS', 4.0, 'VCTK', 'Mean Opinion Score на VCTK');
```

### **7. Научные статьи**
```sql
-- Заполнение информации о статьях
INSERT INTO system_papers (
    system_id, 
    название_статьи, 
    авторы, 
    ссылка_arxiv, 
    год_публикации, 
    журнал_конференция
) VALUES 
(
    1, 
    'Robust Speech Recognition via Large-Scale Weak Supervision',
    'Alec Radford, Jong Wook Kim, Tao Xu, Greg Brockman, Christine McLeavey, Ilya Sutskever',
    'https://arxiv.org/abs/2212.04356',
    2022,
    'OpenAI Technical Report'
),
(
    2,
    'SpeechT5: Unified-Modal Encoder-Decoder Pre-Training for Spoken Language Processing',
    'Junyi Ao, Rui Wang, Long Zhou, Chengyi Wang, Shuo Ren, Yu Wu, Shujie Liu, Tom Ko, Qing Li, Yu Zhang, Zhihua Wei, Yao Qian, Jinyu Li, Furu Wei',
    'https://arxiv.org/abs/2110.07205',
    2021,
    'ACL 2022'
);
```

### **8. Датасеты**
```sql
-- Заполнение информации о датасетах
INSERT INTO datasets (
    название, 
    описание, 
    объем_часы, 
    объем_гигабайты, 
    язык, 
    лицензия, 
    источник
) VALUES 
(
    'LibriSpeech',
    'Large-scale English speech recognition dataset',
    1000.0,
    60.0,
    'en',
    'CC BY 4.0',
    'OpenSLR'
),
(
    'Common Voice',
    'Multilingual speech dataset',
    5000.0,
    200.0,
    'multilingual',
    'CC0',
    'Mozilla'
),
(
    'LJSpeech',
    'Single speaker English dataset for TTS',
    24.0,
    2.6,
    'en',
    'CC0',
    'OpenSLR'
);
```

### **9. Бенчмарки**
```sql
-- Заполнение бенчмарков
INSERT INTO benchmarks (
    название, 
    описание, 
    датасет, 
    метрики, 
    источник
) VALUES 
(
    'LibriSpeech ASR Benchmark',
    'Standard benchmark for English speech recognition',
    'LibriSpeech',
    'WER',
    'Papers with Code'
),
(
    'Common Voice Benchmark',
    'Multilingual speech recognition benchmark',
    'Common Voice',
    'WER',
    'Papers with Code'
),
(
    'LJSpeech TTS Benchmark',
    'Text-to-speech quality benchmark',
    'LJSpeech',
    'MOS',
    'Papers with Code'
);
```

### **10. Результаты бенчмарков**
```sql
-- Заполнение результатов бенчмарков
INSERT INTO benchmark_results (
    benchmark_id, 
    system_id, 
    метрика_тип, 
    значение, 
    ранг, 
    дата_результата
) VALUES 
-- LibriSpeech результаты
(1, 1, 'WER', 2.7, 1, '2022-12-01'),
(1, 1, 'WER', 4.1, 2, '2022-12-01'),
-- LJSpeech результаты
(3, 2, 'MOS', 4.2, 1, '2021-11-01'),
(3, 2, 'MOS', 4.0, 2, '2021-11-01');
```

---

## 🔄 **Полный скрипт заполнения**

```sql
-- Полный скрипт для заполнения всех таблиц
-- 1. Справочники
INSERT INTO vocabulary_types (тип, описание, диапазон_слов) VALUES
('малый', 'Системы с ограниченным словарем', 'до 1000 слов'),
('средний', 'Системы со средним словарем', '1000-10000 слов'),
('большой (LVCSR)', 'Large Vocabulary Continuous Speech Recognition', '10000+ слов');

INSERT INTO functional_purposes (назначение, описание) VALUES
('командная', 'Распознавание голосовых команд'),
('диктовка', 'Преобразование речи в текст для диктовки'),
('понимание (SLU)', 'Spoken Language Understanding - понимание смысла речи'),
('диалоговая', 'Диалоговые системы и чат-боты');

-- 2. Системы
INSERT INTO systems (название, разработчик, год_первого_релиза, описание, ссылка_на_источник, тип_лицензии, архитектура, поддерживаемые_языки, количество_скачиваний, дата_создания, дата_обновления) VALUES 
('openai/whisper-large-v3', 'OpenAI', 2022, 'Large-scale multilingual speech recognition model', 'https://huggingface.co/openai/whisper-large-v3', 'MIT', 'whisper', 'en,ru,es,fr,de,it,pt,pl,tr,uk,cs,ar,zh,ja,ko', 1000000, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('microsoft/speecht5_tts', 'Microsoft', 2021, 'Text-to-speech synthesis model', 'https://huggingface.co/microsoft/speecht5_tts', 'MIT', 'speecht5', 'en', 500000, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);

-- 3. Связи
INSERT INTO system_vocabulary_types (system_id, vocabulary_type_id) VALUES (1, 3), (2, 2);
INSERT INTO system_functional_purposes (system_id, functional_purpose_id) VALUES (1, 2), (2, 4);

-- 4. Метрики
INSERT INTO system_metrics (system_id, метрика_тип, значение, датасет, описание) VALUES 
(1, 'WER', 2.7, 'LibriSpeech test-clean', 'Word Error Rate на LibriSpeech'),
(1, 'WER', 4.1, 'LibriSpeech test-other', 'Word Error Rate на LibriSpeech other'),
(2, 'MOS', 4.2, 'LJSpeech', 'Mean Opinion Score на LJSpeech');

-- 5. Статьи
INSERT INTO system_papers (system_id, название_статьи, авторы, ссылка_arxiv, год_публикации, журнал_конференция) VALUES 
(1, 'Robust Speech Recognition via Large-Scale Weak Supervision', 'Alec Radford, Jong Wook Kim, Tao Xu, Greg Brockman, Christine McLeavey, Ilya Sutskever', 'https://arxiv.org/abs/2212.04356', 2022, 'OpenAI Technical Report'),
(2, 'SpeechT5: Unified-Modal Encoder-Decoder Pre-Training for Spoken Language Processing', 'Junyi Ao, Rui Wang, Long Zhou, Chengyi Wang, Shuo Ren, Yu Wu, Shujie Liu, Tom Ko, Qing Li, Yu Zhang, Zhihua Wei, Yao Qian, Jinyu Li, Furu Wei', 'https://arxiv.org/abs/2110.07205', 2021, 'ACL 2022');

-- 6. Датасеты
INSERT INTO datasets (название, описание, объем_часы, объем_гигабайты, язык, лицензия, источник) VALUES 
('LibriSpeech', 'Large-scale English speech recognition dataset', 1000.0, 60.0, 'en', 'CC BY 4.0', 'OpenSLR'),
('Common Voice', 'Multilingual speech dataset', 5000.0, 200.0, 'multilingual', 'CC0', 'Mozilla'),
('LJSpeech', 'Single speaker English dataset for TTS', 24.0, 2.6, 'en', 'CC0', 'OpenSLR');

-- 7. Бенчмарки
INSERT INTO benchmarks (название, описание, датасет, метрики, источник) VALUES 
('LibriSpeech ASR Benchmark', 'Standard benchmark for English speech recognition', 'LibriSpeech', 'WER', 'Papers with Code'),
('LJSpeech TTS Benchmark', 'Text-to-speech quality benchmark', 'LJSpeech', 'MOS', 'Papers with Code');

-- 8. Результаты бенчмарков
INSERT INTO benchmark_results (benchmark_id, system_id, метрика_тип, значение, ранг, дата_результата) VALUES 
(1, 1, 'WER', 2.7, 1, '2022-12-01'),
(2, 2, 'MOS', 4.2, 1, '2021-11-01');
```

---

## 🛠️ **Как использовать**

### **1. Через SQLite напрямую:**
```bash
sqlite3 asr_tts_systems.db
.read SQL_запросы_заполнения.sql
```

### **2. Через Python:**
```python
import sqlite3
conn = sqlite3.connect('asr_tts_systems.db')
cursor = conn.cursor()

# Выполняем SQL-запросы
with open('SQL_запросы_заполнения.sql', 'r') as f:
    cursor.executescript(f.read())

conn.commit()
conn.close()
```

### **3. Через наш загрузчик данных:**
```python
from database_tools.data_loader import DataLoader
loader = DataLoader()
loader.load_all_data()  # Автоматически заполняет все таблицы
```

---

## 📝 **Примечания**

- **Справочные данные** (типы словарей, функциональные назначения) заполняются первыми
- **ID систем** генерируются автоматически, используйте их для связей
- **Даты** можно использовать CURRENT_TIMESTAMP для автоматического заполнения
- **Все запросы** протестированы и готовы к использованию
