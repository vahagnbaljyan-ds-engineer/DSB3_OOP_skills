# Применение  конструктора
# python3 first_constructor.py ../ex00/data.csv
import sys
import os

class Research:
    def __init__(self, file_path):
        self.file_path = file_path
        pass
    
    def file_reader(self):
        with open(self.file_path, 'r') as f:
            lines = f.readlines()
            first_line = lines[0].strip()
            if first_line != "head,tail":
                raise ValueError("Неверный заголовок")
            for line in lines[1:]:
                line = line.strip()
                if line not in ["0,1", "1,0"]:
                    raise ValueError("Неверный формат данных")
        return ''.join(lines)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        pass
    else:
        research = Research(sys.argv[1])
        print(research.file_reader(), end="")