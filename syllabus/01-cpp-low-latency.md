# A. Modern C++ & Low-Latency Systems

New language needed: **No.** Deepen C++17/20 idioms.
Toolchain: Linux CLI, `g++` / `clang++`, `gdb`, Valgrind, AddressSanitizer / UBSan, `perf`, Google Benchmark.

| Block | Topics to master | Proof of work | Done |
|:--|:--|:--|:-:|
| Core C++ | Pointers, references, RAII, smart pointers, move semantics, rvalue references, `constexpr`, templates, `std::string_view`, `std::optional`, `std::variant` | Custom `unique_ptr<T>` from a blank file | ⬜ |
| STL internals | `vector`, `unordered_map`, `set`, `priority_queue`, iterators, algorithms, custom allocators | Reimplement key operations of 5 core containers | ⬜ |
| Memory layout | Stack vs heap, alignment, padding, 64 B cache lines, false sharing, hot-path discipline (no heap allocations or exceptions in critical loops) | Benchmark AoS vs SoA | ⬜ |
| Concurrency | `std::thread`, mutexes, condition variables, `std::atomic`, memory ordering (acquire / release / relaxed), lock-free design | Lock-free SPSC ring buffer | ⬜ |
| CPU + hardware | Pipelines, L1/L2/L3, branch prediction, TLB, kernel-bypass basics | One-page latency cheat sheet verified by own benchmarks | ⬜ |
| Profiling + debug | `-O3`, `-march=native`, `-Wall -Wextra -fsanitize=address`, `perf stat/record`, Google Benchmark | Profile and optimise a hot loop | ⬜ |

## Latency numbers to memorise, then verify on my own machine

| Operation | Rough figure | My measured |
|:--|:-:|:-:|
| L1 cache reference | ~1 ns | |
| L2 cache reference | ~4 ns | |
| L3 cache reference | ~10–40 ns | |
| Main memory reference | ~100 ns | |
| SSD random read | ~100 µs | |
| Network RTT, same datacenter | ~500 µs | |

Record results in [`../logs/latency-numbers.md`](../logs/latency-numbers.md).
