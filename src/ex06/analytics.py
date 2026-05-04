from random import randint
import logging
# для отправки HTTP-запросов в Telegram
import requests
# чтобы получить токен бота и chat_id
import config

print("analytics.py загружен")

logging.basicConfig(
    filename='./ex06/analytics.log',    # в какой файл писать
    level=logging.INFO,          # какие сообщения записывать (INFO и выше)
    format='%(asctime)s %(message)s',  # формат: дата-время сообщение
    datefmt='%Y-%m-%d %H:%M:%S'        # формат даты и времени
)

class Research:
    def __init__(self, file_path):
        self.file_path = file_path
    
    def file_reader(self, has_header=True):
        logging.info("file_reader: начало")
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
        logging.info(f"file_reader: завершён, строк считано: {len(result)}")
        return result

    def send_telegram_message(self, message):
        url = f"https://api.telegram.org/bot{config.TELEGRAM_TOKEN}/sendMessage"
        payload = {
            'chat_id': config.TELEGRAM_CHAT_ID,
            'text': message
        }
        try:
            response = requests.post(url, json=payload)
            logging.info(f"Telegram: сообщение отправлено - {message}")
        except Exception as e:
            logging.error(f"Telegram: ошибка - {e}")
    
    class Calculations:
        def __init__(self, data):
            self.data = data
        
        def counts(self):
            logging.info("counts: начало")
            heads_count = 0
            tails_count = 0
            for pair in self.data:
                if pair == [1, 0]:
                    heads_count += 1
                elif pair == [0, 1]:
                    tails_count += 1
                else:
                    raise ValueError("Неверный формат данных")
            total = heads_count + tails_count
            logging.info(f"counts: завершён, heads={heads_count}, tails={tails_count}, total={total}")
            return heads_count, tails_count
        
        @staticmethod
        def fractions(heads, tails):
            logging.info("fractions: начало")
            total = heads + tails
            heads_percent = heads / total
            tails_percent = tails / total
            logging.info(f"fractions: завершён, heads={heads_percent:.4f}, tails={tails_percent:.4f}")
            return heads_percent, tails_percent
    
    class Analytics(Calculations):
        def predict_random(self, num_predictions):
            logging.info("predict_random: начало")
            result = []
            for _ in range(num_predictions):
                coin = randint(0, 1)
                if coin == 1:
                    result.append([1, 0])
                else:
                    result.append([0, 1])
            logging.info(f"predict_random: завершён, предсказаний: {len(result)}")
            return result
        
        def predict_last(self):
            return self.data[-1]

        def save_file(self, data, filename, extension='txt'):
            logging.info("save_file: начало")
            full_filename = f"./ex05/{filename}.{extension}"
            with open(full_filename, 'w') as f:
                f.write(str(data))
            logging.info(f"save_file: завершён, сохранён файл {full_filename}")