import sys
from num_series import summarize, random_series, simple_moving_average

def run_checks():
    print("Запуск автономной самопроверки...")
    errors = 0
    try:
        s = summarize([1, 2, 3, 4, 5])
        assert s["mean"] == 3.0 and s["median"] == 3
        print("[OK] Статистика")
    except Exception as e:
        print(f"[FAIL] Статистика: {e}")
        errors += 1
    try:
        assert simple_moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]
        print("[OK] SMA")
    except Exception as e:
        print(f"[FAIL] SMA: {e}")
        errors += 1
    try:
        assert len(random_series(10, seed=42)) == 10
        print("[OK] Генератор")
    except Exception as e:
        print(f"[FAIL] Генератор: {e}")
        errors += 1
    if errors == 0:
        print("\nВсе проверки пройдены успешно!")
    else:
        sys.exit(1)

if __name__ == "__main__":
    run_checks()