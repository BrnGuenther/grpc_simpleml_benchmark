import time
import argparse
import statistics
import grpc
import prediction_pb2
import prediction_pb2_grpc


def run_benchmark(n, features):
    latencies = []
    with grpc.insecure_channel('localhost:5000') as channel:
        stub = prediction_pb2_grpc.MLModelStub(channel)
        for i in range(n):
            req = prediction_pb2.PredictRequest(features=features)
            t0 = time.time()
            try:
                _ = stub.Predict(req, timeout=5)
            except Exception as e:
                print(f"RPC error on request {i}: {e}")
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
