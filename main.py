from calculator import Calculator
from history_logger import HistoryLogger

def main():
    calc = Calculator()
    logger = HistoryLogger()

    res1 = calc.add(10, 5)
    logger.log(f"10 + 5 = {res1}")

    res2 = calc.multiply(4, 3)
    logger.log(f"4 * 3 = {res2}")

    res3 = calc.divide(20, 4)
    logger.log(f"20 / 4 = {res3}")

    print("История вычислений:")
    for record in logger.get_history():
        print(f" - {record}")

if __name__ == "__main__":
    main()