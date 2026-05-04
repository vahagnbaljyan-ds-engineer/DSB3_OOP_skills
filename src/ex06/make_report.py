# python3 ./ex06/make_report.py ./ex00/data.csv
import sys
import config
from analytics import Research

def main():
    if len(sys.argv) != 2:
        sys.exit(0)
    
    research = Research(sys.argv[1])
    data = research.file_reader()
    print(data)
    
    analytics = Research.Analytics(data)
    heads, tails = analytics.counts()
    print(f"{heads} {tails}")
    
    heads_percent, tails_percent = analytics.fractions(heads, tails)
    print(f"{heads_percent:.4f} {tails_percent:.4f}")
    
    predictions = analytics.predict_random(config.NUM_STEPS)
    print(predictions)
    
    last = analytics.predict_last()
    print(last)
    
    # Сохраняем отчёт
    report = config.REPORT.format(
        total=heads+tails,
        heads=heads,
        tails=tails,
        heads_percent=heads_percent*100,
        tails_percent=tails_percent*100,
        num_steps=config.NUM_STEPS,
        predicted_heads=sum(p[0] for p in predictions),
        predicted_tails=sum(p[1] for p in predictions)
    )
    analytics.save_file(report, 'report', 'txt')
    
    try:
        research.send_telegram_message("The report has been successfully created")
    except Exception as e:
        research.send_telegram_message("The report hasn't been created due to an error")

if __name__ == '__main__':
    main()