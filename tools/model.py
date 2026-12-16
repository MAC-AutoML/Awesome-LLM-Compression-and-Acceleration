"""Analytical estimates for dense, equal-length batches. No GPU required."""
import argparse
import math


def _check(positive=(), nonnegative=()):
    if any(not math.isfinite(x) or x <= 0 for x in positive):
        raise ValueError("Expected finite positive inputs")
    if any(not math.isfinite(x) or x < 0 for x in nonnegative):
        raise ValueError("Expected finite nonnegative inputs")


def request_ms(vision, prefill, decode, output_tokens, tau=1, overhead=0):
    """Eq. 1. Times in ms. Prefill includes the first token, tau is tokens/pass."""
    _check((tau, output_tokens), (vision, prefill, decode, overhead))
    if output_tokens < 1 or int(output_tokens) != output_tokens:
        raise ValueError("Output length must be a positive integer")
    return vision + prefill + (output_tokens - 1) * decode / tau + overhead


def memory_gb(weights, batch, context, kv_kib):
    """Weights plus KV in decimal GB. Excludes draft, workspace and allocator."""
    _check((weights, batch, kv_kib), (context,))
    return weights + batch * context * kv_kib * 1024 / 1e9


def crossover(context, draft=4, weights=16.06, kv_kib=128, gflop=16.06,
              tflops=312, bandwidth=2.0):
    """Eq. S1. Return critical batch and limiting context (tokens).

    Assumes one weight read per pass, peak compute and bandwidth, and
    a dense active model. This estimates verification cost, not net speedup.
    """
    _check((weights, kv_kib, gflop, tflops, bandwidth), (context, draft))
    if int(draft) != draft:
        raise ValueError("Draft length must be integral")
    budget = (draft + 1) * gflop * 1e9 * bandwidth / tflops
    limit = budget / (kv_kib * 1024)
    if context >= limit:
        return math.inf, limit
    return weights * 1e9 / (budget - context * kv_kib * 1024), limit


def stage_speedup(fraction, factor, overhead=0):
    """Overhead is a fraction of baseline end-to-end latency."""
    _check((factor,), (fraction, overhead))
    if fraction > 1:
        raise ValueError("Stage share must be at most one")
    return 1 / (1 - fraction + fraction / factor + overhead)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name, default, unit in [
        ("batch", 32, "requests"), ("context", 1024, "tokens per request"),
        ("draft", 4, "draft tokens"), ("weights", 16.06, "dense weights in GB"),
        ("kv-kib", 128.0, "KV KiB per token"), ("gflop", 16.06, "GFLOP per position"),
        ("tflops", 312.0, "peak TFLOP/s"), ("bandwidth", 2.0, "TB/s")]:
        p.add_argument("--" + name, type=type(default), default=default, help=unit)
    a = p.parse_args()
    try:
        boundary, limit = crossover(a.context, a.draft, a.weights, a.kv_kib,
                                    a.gflop, a.tflops, a.bandwidth)
        total = memory_gb(a.weights, a.batch, a.context, a.kv_kib)
    except ValueError as error:
        p.error(str(error))
    regime = "compute" if a.batch > boundary else "memory bandwidth"
    print(f"Weights + KV lower bound   {total:.2f} GB")
    print(f"Context asymptote          {limit:.1f} tokens")
    print("Critical batch             " + (f"{boundary:.2f}" if math.isfinite(boundary)
                                         else "no finite crossover"))
    print(f"Verification bottleneck    {regime}")
    print("Idealized model only. Draft cost, acceptance and available capacity are separate.")


if __name__ == "__main__":
    main()
