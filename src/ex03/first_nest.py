# Вложенный класс
# python3 ./ex03/first_nest.py ./ex00/data.csv
import sys

class Research:
    def __init__(self, file_path):
        self.file_path = file_path
    
    def file_reader(self, has_header = True):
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
                if(line not in ["0,1", "1,0"]):
                    raise ValueError("Неверный формат данных")
                value = list(map(int, line.split(',')))
                result.append(value)
            return result
    class Calculations:
        @staticmethod
        def counts(data):
            heads_count = 0
            tails_count = 0
            for pair in data:
                if(pair == [1,0]):
                    heads_count = heads_count + 1
                elif(pair == [0,1]):
                    tails_count = tails_count + 1
                else:
                    raise ValueError("Неверный формат данных")
            return heads_count, tails_count
        @staticmethod
        def fractions(heads, tails):
            total = heads + tails
            heads_percent = round(heads / total,4)
            tails_percent = round(tails / total,4)
            return heads_percent, tails_percent

if __name__ == '__main__':
    if len(sys.argv) != 2:
        pass
    else:
        research = Research(sys.argv[1])
        data = research.file_reader(has_header = True)
        print(data)
        heads, tails  = Research.Calculations.counts(data)
        print(f"{heads} {tails}")
        heads_percent, tails_percent = Research.Calculations.fractions(heads, tails)
        print(f"{heads_percent} {tails_percent}")