from src.core.job.reducer import Reducer


class WordCountReducer(Reducer):
    def reduce(self, key, values, emit):
        emit(key, sum(values))


class LongWordsReducer(Reducer):
    def reduce(self, key, values, emit):
        emit(key, sum(values))


class VowelConsonantReducer(Reducer):
    def reduce(self, key, values, emit):
        total_v = 0
        total_c = 0

        for val in values:
            v, c = map(int, val.split(','))
            total_v += v
            total_c += c

        total = total_v + total_c
        v_pct = round(total_v / total * 100, 1) if total else 0.0
        c_pct = round(total_c / total * 100, 1) if total else 0.0

        emit(key, f"{key} символів - {v_pct}% голосних, {c_pct}% приголосних")
