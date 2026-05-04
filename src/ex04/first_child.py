# Наследование
# python3 ./ex04/first_child.py ./ex00/data.csv
import sys
from random import randint

class Research:
    def __init__(self, file_path):
        self.file_path = file_path
    
    def file_reader(self, has_header=True):
        with open(self.file_path, 'r') as f:
            lines = f.readlines()
            if has_header:
                first_line = lines[0].strip()
                if first_line != "head,tail":
                    raise ValueError("Неверный заголовок")
                start = 1
            else:
                start = 0
            result = []
            for line in lines[start:]:
                line = line.strip()
                if line not in ["0,1", "1,0"]:
                    raise ValueError("Неверный формат данных")
                value = list(map(int, line.split(',')))
                result.append(value)
            return result
    
    class Calculations:
        def __init__(self, data):
            self.data = data
        
        def counts(self):
            heads_count = 0
            tails_count = 0
            for pair in self.data:
                if pair == [1, 0]:
                    heads_count += 1
                elif pair == [0, 1]:
                    tails_count += 1
                else:
                    raise ValueError("Неверный формат данных")
            return heads_count, tails_count
        
        @staticmethod
        def fractions(heads, tails):
            total = heads + tails
            heads_percent = heads / total
            tails_percent = tails / total
            return heads_percent, tails_percent
    
    class Analytics(Calculations):
        def predict_random(self, num_predictions):
            result = []
            for _ in range(num_predictions):
                coin = randint(0, 1)
                if coin == 1:
                    result.append([1, 0])
                else:
                    result.append([0, 1])
            return result
        
        def predict_last(self):
            return self.data[-1]

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(0)
    
    research = Research(sys.argv[1])
    data = research.file_reader(has_header=True)
    print(data)
    
    analytics = Research.Analytics(data)
    heads, tails = analytics.counts()
    print(f"{heads} {tails}")
    
    heads_percent, tails_percent = analytics.fractions(heads, tails)
    print(f"{heads_percent:.4f} {tails_percent:.4f}")
    
    predictions = analytics.predict_random(3)
    print(predictions)
    
    last = analytics.predict_last()
    print(last)