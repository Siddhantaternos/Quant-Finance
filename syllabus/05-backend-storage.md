# Backend Engineering, Databases, and Networking

This syllabus is most important for quant developers, trading infrastructure engineers, and FinTech backend engineers. Researchers should learn enough SQL and data modeling to work independently with research data.

## What is mandatory?

- **Backend / FinTech / trading infrastructure:** SQL, relational modeling, transaction correctness, API design, testing, failure handling, and observability are core.
- **Quant research:** basic-to-intermediate SQL, joins, aggregation, data types, and reproducible data loading are strongly useful; production service design is usually not a universal prerequisite.
- **Quant trader / model-focused strats:** learn the data interfaces and storage concepts the job uses; depth varies.
- **All tracks:** understand data quality and protect credentials; do not use a cache or an unverified dataset as a source of truth.

PostgreSQL and SQL come before optional Redis or Kafka. Distributed systems, streaming, and advanced reliability topics are specialization material unless the target role needs them.

## Prerequisites and order

Know basic programming, functions, and data structures. Study relational modeling and SQL first; then transactions and indexes; then APIs/networking; then distributed systems and operational concerns. The sections below follow that progression.

## SQL and relational databases

Use PostgreSQL as a learning database. Learn SQL before adding cache or distributed database complexity.

| Unit | Topics |
|---|---|
| Relational modeling | Tables, keys, constraints, normalization, one-to-many and many-to-many relationships |
| Querying | `SELECT`, filtering, joins, grouping, aggregates, subqueries, CTEs, window functions, null semantics |
| Indexing | B-tree indexes, composite indexes, selectivity, query plans, write/read trade-offs |
| Transactions | ACID, commit/rollback, isolation levels, locks, deadlocks, optimistic concurrency |
| Schema evolution | Migrations, compatibility, backfills, constraints, audit history |
| Financial records | Exact decimal representation or integer minor units, immutable ledger entries, double-entry accounting concepts, reconciliation |

**Practice:** model accounts, transfers, and ledger entries. Enforce invariants in the database as well as application code. Test rollback and duplicate requests. Do not represent money as binary floating point for exact accounting.

## Backend and API design

- HTTP fundamentals, REST conventions, status codes, request validation, pagination.
- Serialization, schema versioning, compatibility, and input size limits.
- Authentication and authorization basics; secrets handling; least privilege.
- Idempotency keys for operations that clients may retry.
- Timeouts, retries with backoff, rate limits, circuit breakers, and bounded queues.
- Logging, metrics, traces, health checks, alerting, and incident notes.
- Test pyramid: unit tests, integration tests with a real database, and contract tests.

## Networking

- TCP connection lifecycle, byte streams, framing, retransmission, congestion, and backpressure.
- UDP datagrams, loss, ordering, sequence numbers, and recovery considerations.
- DNS, TLS concepts, sockets, ports, and basic packet inspection.
- Binary/text encodings, endianness, serialization boundaries, and malformed input.
- Trading systems may use specialized multicast or proprietary protocols; learn these from official venue specifications when relevant.

## Distributed systems

- Process failure, partial failure, replication, consistency, and availability trade-offs.
- At-least-once delivery and deduplication; do not assume "exactly once" without defining the boundary.
- Event streams, offsets, consumer groups, replay, schema evolution, and poison messages.
- Backpressure, bounded buffering, ordering guarantees, and idempotent consumers.
- Clock synchronization and event-time versus processing-time semantics.
- Recovery procedures, disaster recovery, and data reconciliation.

## Storage and tool selection

| Tool | Learn when | Do not assume |
|---|---|---|
| PostgreSQL | Transactions, relational queries, financial ledgers, and consistent application state | That every workload should use a relational database alone |
| Redis | Caching, short-lived state, rate limiting, and specific in-memory primitives | That a cache is the source of truth for money movement |
| Kafka or equivalent log | Durable event streams, replay, and decoupled consumers | That a broker automatically solves data correctness or ordering requirements |
| Parquet/object storage | Columnar analytics datasets and historical research data | That file storage replaces transactional application storage |

Choose tools from access patterns, correctness needs, and operational constraints—not from a technology checklist.

## Suggested project

Build a small ledger API:

1. Use PostgreSQL tables for accounts, immutable entries, and transfer requests.
2. Make a transfer atomic and reject invalid or insufficient-balance operations.
3. Add idempotent request handling and deterministic reconciliation.
4. Test duplicate requests, transaction rollback, concurrent updates, and failure/retry paths.
5. Add metrics and document how to run, back up, and recover the service.

## Resources

- [PostgreSQL official tutorial](https://www.postgresql.org/docs/current/tutorial.html)
- [CMU Database Group: Intro to Database Systems (15-445/645)](https://15445.courses.cs.cmu.edu/)
- [MIT 6.1810 Operating System Engineering](https://pdos.csail.mit.edu/6.1810/)
- [Computer Networking: A Top-Down Approach - companion resources](https://gaia.cs.umass.edu/kurose_ross/index.php)
- [Designing Data-Intensive Applications - Martin Kleppmann](https://dataintensive.net/)

## Completion evidence

- Can design normalized tables and write joins, aggregates, and window queries.
- Can explain a transaction boundary, idempotency, and duplicate-delivery handling.
- Can debug a slow query using its plan and justify index choices.
- Can document operational failure behavior, monitoring, and recovery.
- For backend roles, can demonstrate atomic updates and correctness under retries/duplicates in tests.
