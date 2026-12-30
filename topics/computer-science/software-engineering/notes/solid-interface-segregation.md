---
title: SOLID — I: Interface Segregation Principle (ISP)
topic: computer-science
tags:
  - solid
  - isp
  - clean-code
updated: 2026-12-30
---

# I — Interface Segregation Principle (Zasada Segregacji Interfejsów)

> *„Klienci nie powinni być zmuszani do zależności od interfejsów, których nie używają.”*

Lepiej mieć kilka **małych, wyspecjalizowanych interfejsów** (*role interfaces*) niż jeden „gruby” interfejs (*fat interface*), który każe każdej implementacji pisać puste metody albo rzucać `NotImplementedError` / `TODO()`.

---

## 1. Antyprzykład vs Rozwiązanie

```kotlin
// ❌ Gruby interfejs — prosty czytnik musi implementować zapis i kasowanie
interface DocumentStore {
    fun read(id: String): ByteArray
    fun write(id: String, data: ByteArray)
    fun delete(id: String)
}

class ReadOnlyArchiveStore : DocumentStore {
    override fun read(id: String): ByteArray = ...
    override fun write(id: String, data: ByteArray) = throw UnsupportedOperationException() // 🚩
    override fun delete(id: String) = throw UnsupportedOperationException() // 🚩
}
```

```kotlin
// ✅ Podział zgodny z ISP
interface DocumentReader {
    fun read(id: String): ByteArray
}

interface DocumentWriter {
    fun write(id: String, data: ByteArray)
    fun delete(id: String)
}

class ReadOnlyArchiveStore : DocumentReader {
    override fun read(id: String): ByteArray = ...
}

class S3DocumentStore : DocumentReader, DocumentWriter {
    override fun read(id: String): ByteArray = ...
    override fun write(id: String, data: ByteArray) = ...
    override fun delete(id: String) = ...
}
```

---

## 2. Korzyść w testach i Springu

* Gdy serwis raportowy zależy wyłącznie od `DocumentReader` (zamiast całego `S3DocumentStore`), w testach jednostkowych podstawiasz prostego stub/fake'a z **jedną metodą**, a ponadto nie ryzykujesz przypadkowego usunięcia pliku z poziomu modułu tylko do odczytu.
* W Spring Data dobrą ilustracją ISP jest podział na `Repository` / `PagingAndSortingRepository` / własne interfejsy z wybranymi metodami zamiast wystawiania `JpaRepository.deleteAll()` w każdym serwisie.
