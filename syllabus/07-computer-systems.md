# Computer Systems, Machines, and Operating Systems

This course answers "what is the computer doing while my program runs?" It is essential for quant developers and performance engineers, and useful to anyone building production data or trading systems. Learn portable concepts first; hardware details depend on the actual machine.

## What is mandatory?

- **Low-latency / performance / systems engineering:** Linux, process/thread basics, memory hierarchy, networking, concurrency correctness, profiling, and reproducible measurement are core.
- **General software engineering:** understand processes, memory, debugging, and basic networking; deep NUMA, kernel bypass, and lock-free work are not universal.
- **Research / trading / bank quant:** system details depend on the role; basic computer and numerical literacy is sufficient unless the job includes engineering.
- **All learners:** reason from measurements on the actual machine. There is no single latency table that applies to all hardware.

Do not begin with FPGA, kernel bypass, or lock-free algorithms. First master sequential code, basic operating systems, ordinary networking, and correct benchmarking.

## Prerequisites and order

Know basic programming and data structures; quant developers should complete the core C++ units in [the C++ syllabus](01-cpp-low-latency.md). Study computer architecture and memory before OS-level performance; learn correct threads and networking before specialized low-latency techniques.

## 1. Computer architecture

- Binary and hexadecimal; integer representation; signedness; overflow; floating-point representation and rounding.
- CPU pipeline, instruction-level parallelism, branch prediction, and why instruction count is not the same as elapsed time.
- Registers and execution units at a conceptual level.
- Cache hierarchy (L1/L2/L3), cache lines, locality, prefetching, and false sharing.
- RAM, virtual memory, page tables, TLBs, page faults, huge pages, and NUMA awareness.
- Storage hierarchy: registers → caches → RAM → SSD/network storage; understand that latency varies greatly by platform.

**Practice:** compare sequential and random memory access; measure data sizes that fit in different working sets; record machine, OS, compiler, and method in [`latency-numbers.md`](../supporting-materials/logs/latency-numbers.md). Do not memorize textbook latencies as promises.

## 2. Operating systems and Linux

- Processes versus threads; scheduling and context switches.
- Address spaces, virtual memory, memory mapping, page faults, and permissions.
- System calls, file descriptors, pipes, signals, and process lifecycle.
- Synchronization: mutexes, condition variables, semaphores, atomics; data races and deadlocks.
- Filesystems, buffering, durability, and the difference between write completion and persistent storage.
- Linux command line, shell scripts, permissions, environment, `strace`, `top`/`htop`, `ps`, `lsof`, and logs.
- Debugging with `gdb`; profiling with `perf` where available; sanitizers and race-detection concepts.

## 3. Concurrency and parallelism

- Decompose work and identify shared mutable state.
- Understand race conditions, critical sections, lock ordering, deadlock, starvation, and contention.
- Learn memory visibility and ordering before attempting lock-free structures.
- Distinguish CPU parallelism from asynchronous I/O and throughput from latency.
- Apply backpressure and bounded queues; avoid unbounded work accumulation.

**Practice sequence:** thread-safe counter → producer/consumer queue → single-producer/single-consumer ring buffer → profile contention. Prioritize correctness and stress tests over cleverness.

## 4. Networking and performance path

- NIC, kernel networking stack, sockets, TCP/UDP, buffers, interrupts, and context switches.
- Latency components: serialization, queueing, scheduling, network transit, and remote processing.
- Packet loss, ordering, retransmission, multicast concepts, and recovery.
- Kernel bypass and specialized hardware are advanced, platform-specific topics; understand the normal path first.
- Measure round trips with a clear clock source and avoid claiming nanosecond precision without suitable tools.

## 5. Measurement discipline

- Separate correctness tests, microbenchmarks, and production telemetry.
- Record CPU model, cores, RAM, OS/kernel, compiler, build flags, input distribution, warm-up, repetition count, and system load.
- Report distributions and percentiles when tail behavior matters; include sample count.
- Use profiling to identify a bottleneck before changing code.
- Benchmark realistic workloads and compare one change at a time.
- Account for clock scaling, thermal behavior, background processes, compiler optimization, and measurement overhead.

## Videos and course resources

- [MIT 6.1810 Operating System Engineering](https://pdos.csail.mit.edu/6.1810/2023/) - lecture materials and xv6 labs.
- [MIT 6.172 Performance Engineering](https://ocw.mit.edu/courses/6-172-performance-engineering-fall-2018/) - performance analysis and optimization.
- [Computer Systems: A Programmer's Perspective - course materials](https://csapp.cs.cmu.edu/) - systems concepts and labs.
- [Computer architecture lectures - YouTube search](https://www.youtube.com/results?search_query=university+computer+architecture+lecture+cache+memory+pipeline)
- [Operating systems lectures - YouTube search](https://www.youtube.com/results?search_query=MIT+6.1810+Operating+System+Engineering+lectures)

## Completion evidence

- Can explain a program's path through CPU, memory, OS, and network at a useful conceptual level.
- Can use debugger/profiler/sanitizer evidence to investigate a specific issue.
- Can construct a repeatable benchmark and report its limitations.
- Can explain a concurrency design and its safety properties before optimizing it.
- For performance roles, can identify and measure a bottleneck before proposing a machine-level optimization.
