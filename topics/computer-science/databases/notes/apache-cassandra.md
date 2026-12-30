---
title: Apache Cassandra — architektura Masterless i modelowanie pod zapytania
topic: computer-science
tags:
  - nosql
  - cassandra
  - distributed-systems
updated: 2026-12-30
---

# Apache Cassandra — Baza Szerokokolumnowa

Cassandra jest projektowana pod **masowe zapisy**, **brak pojedynczego punktu awarii (SPOF)** oraz **liniowe skalowanie** na dziesiątkach węzłów i wielu datacenter.

---

## 1. Architektura pod spodem

* **Masterless Ring (Peer-to-Peer):** nie ma jednego lidera/mastera! Każdy węzeł może przyjąć dowolne zapytanie (*Coordinator*) i przekierować je do węzłów przechowujących dany zakres tokenów (Consistent Hashing).
* **Dlaczego zapis jest tak szybki?** Cassandra **nie szuka i nie nadpisuje** miejsca na dysku przy zapisie (brak losowego I/O jak w B-Tree!). Zapis idzie sekwencyjnie do **CommitLog** (trwałość) + **Memtable** (RAM), a po zapełnieniu zrzucany jest jako niemutowalny plik **SSTable** na dysk. (Usuwanie to zapis specjalnego znacznika *Tombstone*, a łączenie plików odbywa się w tle podczas *Compaction*).

---

## 2. Query-Driven Data Modeling (Klucz na rozmowy!)

W Cassandrze **NIE ma `JOIN`ów ani dowolnego `WHERE`**!
Zasada projektowania jest odwrotna niż w SQL:
1. Najpierw wypisujesz **wszystkie zapytania** aplikacji.
2. Dla każdego zapytania tworzysz **dedykowaną tabelę** (świadoma denormalizacja i duplikacja danych!).

### Anatomia klucza: `PRIMARY KEY ((partition_key_1, partition_key_2), clustering_key_1, clustering_key_2)`
* **Partition Key (prosty `user_id` lub złożony `(tenant_id, day)` — w klauzuli CQL `PRIMARY KEY ((tenant_id, day), created_at)`):** wyznacza przez funkcję skrótu, **na których węzłach w klastrze** leży wiersz. Każde zapytanie `SELECT` musi podawać pełny Partition Key!
  * *Pułapka Hot Partition:* jeśli wszystkie rekordy trafią pod jeden Partition Key (np. `day = '2026-12-30'`), jeden węzeł dostanie cały ruch. Rozwiązanie: dodanie *bucketingu*, np. `PRIMARY KEY ((day, bucket_0_to_99), created_at, event_id)`.
* **Clustering Key:** decyduje o **sortowaniu wierszy na dysku wewnątrz tej samej partycji** (np. `created_at DESC`) — dzięki temu zapytania zakresowe po dacie są błyskawiczne!

---

## 3. Tunable Consistency (W + R > RF)

Przy współczynniku replikacji `RF = 3` (każda partycja na 3 węzłach) możesz wybierać poziom spójności per zapytanie:
* `ONE` — najszybsze, odpowiada 1 replika.
* **`QUORUM`** — musi odpowiedzieć większość replik ($\lfloor RF/2 \rfloor + 1 = 2$). Gdy zarówno zapis (`W = QUORUM`), jak i odczyt (`R = QUORUM`) spełniają **$W + R > RF$** ($2 + 2 > 3$), zbiory replik się przecinają i otrzymujesz **silną spójność**!
