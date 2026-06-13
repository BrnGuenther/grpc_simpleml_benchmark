import time
import argparse
import statistics
import requests


def run_benchmark(n, features):
    latencies = []
    url = 'http://localhost:5001/predict'
    payload = {'features': features}
    for i in range(n):
        t0 = time.time()
        try:
            r = requests.post(url, json=payload, timeout=5)
            r.raise_for_status()
        except Exception as e:
            print(f"HTTP error on request {i}: {e}")
            break
        t1 = time.time()
        latencies.append((t1 - t0) * 1000)

    if not latencies:
        print("No successful requests recorded.")
        return

    print(f"Requests: {len(latencies)}")
    print(f"Mean latency: {statistics.mean(latencies):.2f} ms")
    print(f"Median latency: {statistics.median(latencies):.2f} ms")
    print(f"P95 latency: {statistics.quantiles(latencies, n=100)[94]:.2f} ms")
    print(f"Min latency: {min(latencies):.2f} ms")
    print(f"Max latency: {max(latencies):.2f} ms")


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--n', type=int, default=200, help='Number of requests')
    p.add_argument('--value', type=float, default=1.0, help='Feature value')
    args = p.parse_args()

    run_benchmark(args.n, [args.value])
