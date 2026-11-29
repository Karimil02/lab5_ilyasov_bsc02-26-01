from __future__ import annotations
import argparse
import csv
import json
import sys
from typing import List, Optional, Tuple

from num_series import (
    random_series, sine_series, trend_series, normal_series,
    summarize, mode,
    simple_moving_average, centered_moving_average, exponential_moving_average,
    weighted_moving_average,
    save_series_json, load_series_auto,
    benchmark_moving_average,
)

def build_series(kind: str, n: int, seed: int) -> List[float]:
    if kind == "random":
        return random_series(n, low=-50, high=50, seed=seed)
    if kind == "sine":
        return sine_series(n, amplitude=10, frequency=2, noise=1.5, seed=seed)
    if kind == "trend":
        return trend_series(n, start=0, step=1.0, noise=0.5, seed=seed)
    if kind == "normal":
        return normal_series(n, mu=50, sigma=10, seed=seed)
    raise ValueError(f"Неизвестный тип ряда: {kind!r}")

def obtain_series(args: argparse.Namespace) -> Tuple[List[float], str]:
    if args.load:
        data = load_series_auto(args.load)
        return data, f"файл: {args.load}"
    data = build_series(args.kind, args.n, args.seed)
    return data, f"сгенерирован ({args.kind}, n={args.n}, seed={args.seed})"

def export_series_csv(path: str, data: List[float]) -> None:
    try:
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["i", "value"])
            for i, v in enumerate(data):
                w.writerow([i, v])
    except OSError as err:
        raise ValueError(f"Не удалось записать CSV {path}: {err}") from err

def print_series(title: str, values: List[float], fmt: str = "{:>10.3f}") -> None:
    print(f"\n{title} (n={len(values)}):")
    print("  " + " ".join(fmt.format(v) for v in values))

def print_header(source: str) -> None:
    print(f"Источник данных: {source}\n")

def print_stats(stats: dict, mode_val: list) -> None:
    print(f"Среднее арифметическое : {stats['mean']:>10.4f}")
    print(f"Медиана                : {stats['median']:>10.4f}")
    print(f"Размах (max - min)     : {stats['spread']:>10.4f}")
    print(f"min / max              : {stats['min']:>10.4f} / {stats['max']:>10.4f}")
    mode_str = ", ".join(f"{x:.2f}" for x in mode_val[:5])
    print(f"Мода                   : {mode_str}")

def print_footer() -> None:
    print()

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Алгоритмическая обработка числовых рядов",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
        epilog="Пример: python main.py --kind normal --n 500 --benchmark",
    )
    parser.add_argument("--kind", choices=["random", "sine", "trend", "normal"], default="normal", help="тип генерируемого ряда")
    parser.add_argument("--n", type=int, default=500, help="количество точек в ряде")
    parser.add_argument("--seed", type=int, default=42, help="зерно ГПСЧ")
    parser.add_argument("--load", metavar="PATH", help="загрузить ряд из файла")
    parser.add_argument("--save", metavar="PATH", help="сохранить ряд в JSON")
    parser.add_argument("--export", metavar="FILE", help="экспортировать ряд в CSV")
    parser.add_argument("--json", action="store_true", help="вывести результат в JSON")
    parser.add_argument("--window", type=int, default=10, help="размер окна")
    parser.add_argument("--alpha", type=float, default=0.3, help="коэффициент EMA")
    parser.add_argument("--benchmark", action="store_true", help="замерить время SMA")
    return parser

def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)

    try:
        data, source = obtain_series(args)
    except ValueError as err:
        print(f"Ошибка получения ряда: {err}", file=sys.stderr)
        return 1

    if args.save:
        meta = {"source": source}
        if not args.load:
            meta.update({"kind": args.kind, "seed": args.seed})
        try:
            save_series_json(data, args.save, meta=meta)
            print(f"[сохранено] {args.save} ({len(data)} точек)")
        except ValueError as err:
            print(f"Ошибка сохранения: {err}", file=sys.stderr)
            return 1

    if args.export:
        try:
            export_series_csv(args.export, data)
            print(f"[экспортировано] {args.export} ({len(data)} точек)")
        except ValueError as err:
            print(f"Ошибка экспорта: {err}", file=sys.stderr)
            return 1

    try:
        stats = summarize(data)
        data_mode = mode(data)
        sma = simple_moving_average(data, args.window)
        wma = weighted_moving_average(data, args.window)
        ema = exponential_moving_average(data, args.alpha)
        cma = centered_moving_average(data, args.window) if args.window % 2 == 1 else None
    except ValueError as err:
        print(f"Ошибка анализа: {err}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps({"data": data, "stats": stats, "sma": sma, "wma": wma, "mode": data_mode}, indent=2))
        return 0

    print_header(source)
    print_stats(stats, data_mode)
    print_series("Исходный ряд", data)
    print_series(f"SMA (window={args.window})", sma)
    print_series(f"WMA (window={args.window})", wma)
    print_series(f"EMA (alpha={args.alpha})", ema)
    if cma is not None:
        print_series(f"Центрированное MA (window={args.window})", cma)

    if args.benchmark:
        print("-" * 60)
        print("Замер времени выполнения SMA (среднее за 1000 повторов):")
        timings = benchmark_moving_average(data, args.window, repeats=1000)
        print(f"  Список (list)  : {timings['list']:.8f} c")
        print(f"  Очередь (deque): {timings['deque']:.8f} c")
        print(f"  Отношение (список/очередь): {timings['list']/timings['deque']:.2f}")

    print_footer()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())