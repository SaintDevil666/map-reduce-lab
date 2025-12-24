from src.core.job.mapper import Mapper

VOWELS = 'aeiouAEIOUаеєиіїоуюяАЕЄИІЇОУЮЯ'


class WordCountMapper(Mapper):
    def map(self, record, emit):
        for token in str(record).split():
            word = ''.join(c for c in token if c.isalpha())
            if word:
                emit(word.lower(), 1)


class LongWordsMapper(Mapper):
    def map(self, record, emit):
        for token in str(record).split():
            word = ''.join(c for c in token if c.isalpha())
            if len(word) > 5:
                emit(word.lower(), 1)


class VowelConsonantMapper(Mapper):
    def map(self, record, emit):
        for token in str(record).split():
            word = ''.join(c for c in token if c.isalpha())
            if not word:
                continue

            v = sum(1 for c in word if c in VOWELS)
            cons = len(word) - v
            emit(len(word), f"{v},{cons}")
