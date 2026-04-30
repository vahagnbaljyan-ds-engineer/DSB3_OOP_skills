# Применение метода
# python3 first_method.py
class Research:
    def file_reader(self):
        with open('../ex00/data.csv', 'r') as f:
            return f.read()

if __name__ == '__main__':
    research = Research()
    print(research.file_reader())