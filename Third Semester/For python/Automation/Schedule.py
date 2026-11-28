import schedule
schedule.every(5).seconds.do(task)
schedule.every(1).minutes.do(task)
schedule.every().day.at("09:00").do(task)
