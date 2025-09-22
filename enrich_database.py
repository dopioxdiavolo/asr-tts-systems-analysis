#!/usr/bin/env python3
"""
Скрипт для обогащения базы данных интересными тестовыми данными
"""

import sys
import os
import sqlite3
from datetime import datetime, date

# Добавляем пути к модулям
sys.path.append(os.path.join(os.path.dirname(__file__), 'database_tools'))

def enrich_database():
    """
    Добавляет интересные тестовые данные в базу
    """
    print("=== ОБОГАЩЕНИЕ БАЗЫ ДАННЫХ ===")
    print()
    
    conn = sqlite3.connect('asr_tts_systems.db')
    cursor = conn.cursor()
    
    try:
        # 1. Добавляем больше систем
        print("🤖 Добавляем больше систем...")
        
        additional_systems = [
            ('google/wav2vec2-large-960h', 'Google', 2020, 'Large-scale self-supervised learning for speech recognition', 'https://huggingface.co/google/wav2vec2-large-960h', 'Apache-2.0', 'wav2vec2', 'en,de,fr,es,it,pt,pl,ru,zh,ja,ko', 800000),
            ('facebook/wav2vec2-base-960h', 'Facebook', 2020, 'Base model for speech recognition', 'https://huggingface.co/facebook/wav2vec2-base-960h', 'MIT', 'wav2vec2', 'en', 600000),
            ('nvidia/tacotron2', 'NVIDIA', 2017, 'Neural speech synthesis', 'https://huggingface.co/nvidia/tacotron2', 'MIT', 'tacotron2', 'en', 400000),
            ('microsoft/fastspeech2', 'Microsoft', 2020, 'Fast neural speech synthesis', 'https://huggingface.co/microsoft/fastspeech2', 'MIT', 'fastspeech2', 'en,zh,ja', 300000),
            ('coqui/tts', 'Coqui', 2021, 'Multi-speaker TTS', 'https://huggingface.co/coqui/tts', 'MPL-2.0', 'tacotron', 'en,es,fr,de,it,pt,pl,tr,ru,zh,ja,ko', 200000),
            ('speechbrain/spkrec-ecapa-voxceleb', 'SpeechBrain', 2021, 'Speaker recognition', 'https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb', 'Apache-2.0', 'ecapa', 'en', 150000),
            ('huggingface/transformers', 'Hugging Face', 2019, 'General purpose transformers', 'https://huggingface.co/huggingface/transformers', 'Apache-2.0', 'transformer', 'multilingual', 5000000),
            ('stt-english', 'Mozilla', 2019, 'DeepSpeech English model', 'https://huggingface.co/mozilla/stt-english', 'MPL-2.0', 'deepspeech', 'en', 250000)
        ]
        
        for system in additional_systems:
            cursor.execute('''
                INSERT INTO systems (название, разработчик, год_первого_релиза, описание, ссылка_на_источник, тип_лицензии, архитектура, поддерживаемые_языки, количество_скачиваний, дата_создания, дата_обновления)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
            ''', system)
        
        print(f"✅ Добавлено {len(additional_systems)} систем")
        
        # 2. Добавляем метрики производительности
        print("📊 Добавляем метрики производительности...")
        
        # Получаем ID систем
        cursor.execute('SELECT id, название, архитектура FROM systems;')
        systems = cursor.fetchall()
        
        metrics_data = []
        for system_id, name, arch in systems:
            if 'whisper' in name.lower():
                metrics_data.extend([
                    (system_id, 'WER', 2.7, 'LibriSpeech test-clean', 'en', '2022-12-01'),
                    (system_id, 'WER', 4.1, 'LibriSpeech test-other', 'en', '2022-12-01'),
                    (system_id, 'BLEU', 85.2, 'Common Voice', 'en', '2022-12-01')
                ])
            elif 'speecht5' in name.lower():
                metrics_data.extend([
                    (system_id, 'MOS', 4.2, 'LJSpeech', 'en', '2021-11-01'),
                    (system_id, 'MOS', 4.0, 'VCTK', 'en', '2021-11-01')
                ])
            elif 'wav2vec' in name.lower():
                metrics_data.extend([
                    (system_id, 'WER', 1.9, 'LibriSpeech test-clean', 'en', '2020-10-01'),
                    (system_id, 'WER', 3.2, 'LibriSpeech test-other', 'en', '2020-10-01')
                ])
            elif 'tacotron' in name.lower() or 'fastspeech' in name.lower():
                metrics_data.extend([
                    (system_id, 'MOS', 4.1, 'LJSpeech', 'en', '2020-06-01'),
                    (system_id, 'MOS', 3.9, 'VCTK', 'en', '2020-06-01')
                ])
        
        for metric in metrics_data:
            cursor.execute('''
                INSERT INTO system_metrics (system_id, метрика_тип, значение, датасет, язык, дата_измерения)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', metric)
        
        print(f"✅ Добавлено {len(metrics_data)} метрик")
        
        # 3. Добавляем научные статьи
        print("📚 Добавляем научные статьи...")
        
        papers_data = [
            (1, 'Robust Speech Recognition via Large-Scale Weak Supervision', 'https://arxiv.org/abs/2212.04356', 2022, 'Alec Radford, Jong Wook Kim, Tao Xu, Greg Brockman, Christine McLeavey, Ilya Sutskever'),
            (2, 'SpeechT5: Unified-Modal Encoder-Decoder Pre-Training for Spoken Language Processing', 'https://arxiv.org/abs/2110.07205', 2021, 'Junyi Ao, Rui Wang, Long Zhou, Chengyi Wang, Shuo Ren, Yu Wu, Shujie Liu, Tom Ko, Qing Li, Yu Zhang, Zhihua Wei, Yao Qian, Jinyu Li, Furu Wei'),
            (3, 'wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations', 'https://arxiv.org/abs/2006.11477', 2020, 'Alexei Baevski, Yuhao Zhou, Abdelrahman Mohamed, Michael Auli'),
            (4, 'Natural TTS Synthesis by Conditioning WaveNet on Mel Spectrogram Predictions', 'https://arxiv.org/abs/1712.05884', 2017, 'Jonathan Shen, Ruoming Pang, Ron J. Weiss, Mike Schuster, Navdeep Jaitly, Zongheng Yang, Zhifeng Chen, Yu Zhang, Yuxuan Wang, RJ Skerry-Ryan, Rif A. Saurous, Yannis Agiomyrgiannakis, Yonghui Wu'),
            (5, 'FastSpeech 2: Fast and High-Quality End-to-End Text to Speech', 'https://arxiv.org/abs/2006.04558', 2020, 'Yi Ren, Chenxu Hu, Xu Tan, Tao Qin, Sheng Zhao, Zhou Zhao, Tie-Yan Liu')
        ]
        
        for paper in papers_data:
            cursor.execute('''
                INSERT INTO system_papers (system_id, название_статьи, ссылка_arxiv, год_публикации, авторы)
                VALUES (?, ?, ?, ?, ?)
            ''', paper)
        
        print(f"✅ Добавлено {len(papers_data)} статей")
        
        # 4. Добавляем бенчмарки
        print("🏆 Добавляем бенчмарки...")
        
        benchmarks_data = [
            ('LibriSpeech ASR Benchmark', 'ASR', 'LibriSpeech', 'Standard benchmark for English speech recognition', 'https://paperswithcode.com/dataset/librispeech', 'Papers with Code'),
            ('Common Voice Benchmark', 'ASR', 'Common Voice', 'Multilingual speech recognition benchmark', 'https://paperswithcode.com/dataset/common-voice', 'Papers with Code'),
            ('LJSpeech TTS Benchmark', 'TTS', 'LJSpeech', 'Text-to-speech quality benchmark', 'https://paperswithcode.com/dataset/ljspeech', 'Papers with Code'),
            ('VCTK TTS Benchmark', 'TTS', 'VCTK', 'Multi-speaker TTS benchmark', 'https://paperswithcode.com/dataset/vctk', 'Papers with Code'),
            ('VoxCeleb Speaker Recognition', 'Speaker Recognition', 'VoxCeleb', 'Speaker verification benchmark', 'https://paperswithcode.com/dataset/voxceleb', 'Papers with Code')
        ]
        
        for benchmark in benchmarks_data:
            cursor.execute('''
                INSERT INTO benchmarks (название, задачи, датасет, описание, ссылка, источник)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', benchmark)
        
        print(f"✅ Добавлено {len(benchmarks_data)} бенчмарков")
        
        # 5. Добавляем результаты бенчмарков
        print("📈 Добавляем результаты бенчмарков...")
        
        # Получаем ID бенчмарков
        cursor.execute('SELECT id, название FROM benchmarks;')
        benchmarks = cursor.fetchall()
        
        benchmark_results = []
        for system_id, name, arch in systems:
            if 'whisper' in name.lower():
                benchmark_results.extend([
                    (1, system_id, 1, 'WER', 2.7, 'test-clean', 'https://arxiv.org/abs/2212.04356', 'https://github.com/openai/whisper', '2022-12-01'),  # LibriSpeech
                    (2, system_id, 2, 'WER', 3.1, 'test', 'https://arxiv.org/abs/2212.04356', 'https://github.com/openai/whisper', '2022-12-01')   # Common Voice
                ])
            elif 'wav2vec' in name.lower():
                benchmark_results.extend([
                    (1, system_id, 1, 'WER', 1.9, 'test-clean', 'https://arxiv.org/abs/2006.11477', 'https://github.com/pytorch/fairseq', '2020-10-01'),  # LibriSpeech
                    (2, system_id, 1, 'WER', 2.3, 'test', 'https://arxiv.org/abs/2006.11477', 'https://github.com/pytorch/fairseq', '2020-10-01')   # Common Voice
                ])
            elif 'speecht5' in name.lower():
                benchmark_results.extend([
                    (3, system_id, 1, 'MOS', 4.2, 'test', 'https://arxiv.org/abs/2110.07205', 'https://github.com/microsoft/SpeechT5', '2021-11-01'),  # LJSpeech
                    (4, system_id, 2, 'MOS', 4.0, 'test', 'https://arxiv.org/abs/2110.07205', 'https://github.com/microsoft/SpeechT5', '2021-11-01')   # VCTK
                ])
        
        for result in benchmark_results:
            cursor.execute('''
                INSERT INTO benchmark_results (benchmark_id, system_id, ранг, метрика_тип, значение, датасет_раздел, ссылка_на_статью, ссылка_на_код, дата_отправки)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', result)
        
        print(f"✅ Добавлено {len(benchmark_results)} результатов бенчмарков")
        
        # 6. Обновляем связи систем с типами словарей и назначениями
        print("🔗 Обновляем связи...")
        
        # Получаем все системы
        cursor.execute('SELECT id, название, архитектура FROM systems;')
        all_systems = cursor.fetchall()
        
        for system_id, name, arch in all_systems:
            # Определяем тип словаря
            if 'whisper' in arch.lower() or 'wav2vec' in arch.lower():
                vocab_type_id = 3  # большой
            elif 'tacotron' in arch.lower() or 'fastspeech' in arch.lower():
                vocab_type_id = 2  # средний
            else:
                vocab_type_id = 2  # средний по умолчанию
            
            # Определяем функциональное назначение
            if 'whisper' in name.lower() or 'wav2vec' in name.lower() or 'deepspeech' in name.lower():
                purpose_id = 2  # диктовка
            elif 'speecht5' in name.lower() or 'tacotron' in name.lower() or 'fastspeech' in name.lower():
                purpose_id = 4  # диалоговая
            elif 'ecapa' in name.lower():
                purpose_id = 1  # командная
            else:
                purpose_id = 2  # диктовка по умолчанию
            
            # Добавляем связи
            cursor.execute('''
                INSERT OR IGNORE INTO system_vocabulary_types (system_id, vocabulary_type_id)
                VALUES (?, ?)
            ''', (system_id, vocab_type_id))
            
            cursor.execute('''
                INSERT OR IGNORE INTO system_functional_purposes (system_id, functional_purpose_id)
                VALUES (?, ?)
            ''', (system_id, purpose_id))
        
        print("✅ Связи обновлены")
        
        # Сохраняем изменения
        conn.commit()
        
        print()
        print("🎯 База данных обогащена!")
        print("📊 Теперь у нас есть:")
        print("  - Больше систем для анализа")
        print("  - Метрики производительности (WER, MOS)")
        print("  - Научные статьи")
        print("  - Бенчмарки и результаты")
        print("  - Правильные связи между таблицами")
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        conn.rollback()
        return 1
    finally:
        conn.close()
    
    return 0

if __name__ == "__main__":
    exit_code = enrich_database()
    sys.exit(exit_code)
