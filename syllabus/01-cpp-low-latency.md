# C++ Programming and Performance Engineering

This course targets C++17/20 concepts commonly used in systems and trading software. The exact standard and libraries differ by employer. Learn correctness and maintainability before low-level optimization.

## What is mandatory?

- **C++ quant developer / low-latency / trading systems roles:** modern C++ fundamentals, ownership/lifetimes, STL, debugging, testing, and performance measurement are core. Concurrency and networking are required where used by the target system.
- **Hardware / FPGA roles:** digital design and HDL (not covered as a replacement by this C++ course) may be required.
- **Quant research / trading / bank quant:** C++ is not universal. Learn it if target roles use it; otherwise prioritize Python or the language named by actual postings.
- **All programmers:** correctness, readable code, debugging, tests, and version control are more fundamental than lock-free code or micro-optimizations.

Do not treat every C++ feature or advanced performance technique as a hiring prerequisite. Learn the core language first, then deepen toward the role.

## Prerequisites and sequence

Know basic programming ideas (variables, conditions, loops, and functions); use [DSA Foundations](../supporting-materials/drills/dsa/FOUNDATIONS.md) if needed. Within this course, learn language fundamentals and ownership first, then the standard library and tests, then memory/performance, and concurrency last.

## Toolchain and workflow

- Compiler: GCC or Clang on Linux; MSVC is suitable for learning on Windows.
- Build: compiler command line first; then CMake for multi-file projects.
- Debugging: `gdb` or `lldb`; use compiler warnings and sanitizers.
- Testing: a unit-test framework such as GoogleTest or Catch2; test deterministically.
- Performance: measure optimized builds; Google Benchmark or a small controlled harness; Linux `perf` when available.
- Version control: Git; small changes, readable history, reproducible build instructions.

Suggested development build flags: `-Wall -Wextra -Wpedantic`; use AddressSanitizer and UndefinedBehaviorSanitizer during testing where supported. Add optimization flags only for measured performance runs. Do not compare debug builds or measurements from different workloads.

## Syllabus

| Unit | Topics to master | Practice evidence |
|---|---|---|
| 1. Language essentials | Types, expressions, scope, functions, headers, compilation/linking, const correctness, references, pointers, lifetime, `enum class`, namespaces | Build small multi-file programs and diagnose common compiler/linker errors |
| 2. Ownership and resource management | RAII, constructors/destructors, copy/move operations, smart pointers, ownership contracts, exception safety | Implement a small RAII resource wrapper; test move and destruction behavior |
| 3. Standard library | `string`, `vector`, `array`, `deque`, `list`, `map`, `unordered_map`, `set`, algorithms, iterators, `span`, `optional`, `variant` | Select containers based on operation mix; implement selected exercises, not production replacements for all STL |
| 4. Classes and generic programming | Encapsulation, composition, templates, concepts basics, overload resolution, `constexpr`, `string_view`, error handling | Create a small reusable library with clear interface and tests |
| 5. Object and memory model | Stack/heap, object lifetime, alignment, padding, value categories, aliasing, cache locality, allocation costs | Measure array-of-structures versus structure-of-arrays using an appropriate workload |
| 6. Correctness and testing | Assertions, unit tests, property/invariant tests, sanitizers, fuzzing basics, reproducible bug reports | Test boundary cases and run sanitizers; use tests to prevent regressions |
| 7. Concurrency | Threads, mutexes, condition variables, atomics, data races, memory ordering, false sharing, lock-free terminology | Write a correct producer-consumer program; use a race detector where available |
| 8. Performance engineering | Profiling, allocation tracking, branch behavior, batching, data layout, benchmark variance, tail latency | Establish baseline, profile bottleneck, change one thing, remeasure, explain trade-offs |
| 9. Systems integration | TCP/UDP clients, serialization, bounded queues, backpressure, process lifecycle, config and logging | Build a small market-data consumer or event replay application |

### C++ topics in more depth

- Know the difference between owning and non-owning references; do not return dangling views or pointers.
- Understand rule of zero/five, move semantics, and exception-safety guarantees.
- Use STL containers and algorithms appropriately; know asymptotic complexity and common allocation behavior.
- Understand iterators, invalidation rules, hash-table rehashing, and ordered versus unordered containers.
- Use templates and generic algorithms when they improve clarity, not to display language tricks.
- Avoid undefined behavior; signed overflow, data races, invalid references, and type-punning errors can invalidate performance results.
- Avoid premature lock-free programming. First demonstrate correctness with a simple design and tests.

## Resources

- [MIT 6.172 Performance Engineering - course materials](https://ocw.mit.edu/courses/6-172-performance-engineering-fall-2018/) - profiling and performance reasoning.
- [CppCon Back to Basics talks - YouTube search](https://www.youtube.com/results?search_query=CppCon+Back+to+Basics+C%2B%2B) - choose talks on RAII, value categories, templates, and the object model.
- [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines) - reference for safe idioms and design.
- [Compiler Explorer](https://godbolt.org/) - inspect generated assembly for small examples; assembly alone does not prove real-world speed.

## Suggested exercises

1. Write a fixed-capacity ring buffer; test wraparound, empty/full behavior, and ownership.
2. Implement a small owning smart-pointer wrapper for learning; then compare with `std::unique_ptr`.
3. Build an order-book data structure with deterministic unit tests (see [Project 1](../projects/01-cpp-limit-order-book/README.md)).
4. Benchmark AoS versus SoA using both sequential and random access.
5. Build a single-producer/single-consumer queue; verify synchronization and compare only after correctness.
6. Profile a slow program, state the bottleneck, make one change, and reproduce the measurements.

## Completion evidence

- Can build, test, debug, and explain a multi-file C++ project.
- Understand ownership and lifetimes well enough to avoid common memory errors.
- Can use sanitizers and interpret their findings.
- Can state benchmark conditions and distinguish observed results from general claims.
- For C++ systems roles, can choose appropriate STL structures and explain their complexity and invalidation behavior.

Practice checklist: [`README.md`](../supporting-materials/drills/cpp/README.md). Machine details and measurements: [`latency-numbers.md`](../supporting-materials/logs/latency-numbers.md).
