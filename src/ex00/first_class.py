# Применение класса
# python3 first_class.py
class Must_Read:
    with open('data.csv', 'r') as f:
        for line in f:
            print(line, end="")

if __name__ == '__main__':
    Must_Read