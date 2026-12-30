# Sieci, Domeny, Kontenery (Docker) i Podstawy Linuxa

Fundamenty infrastrukturalne wymagane na rozmowach backendowych — atomowe notatki, osobne ćwiczenia oraz interaktywne quizy.

---

## Struktura działu

* **[Roadmapa i śledzenie postępów](roadmap.md)**

### Baza wiedzy (`notes/` — 1 pojęcie = 1 plik)
| Temat | Plik | Zakres |
| :--- | :--- | :--- |
| **IP, Porty, TCP vs UDP** | [`tcp-udp-ip-and-ports.md`](notes/tcp-udp-ip-and-ports.md) | `localhost` vs `0.0.0.0`, zakresy prywatne, TCP 3-way handshake vs UDP |
| **DNS i Domeny** | [`dns-and-domains.md`](notes/dns-and-domains.md) | Rozwiązywanie nazw, TTL, rekordy `A`, `AAAA`, `CNAME`, `MX`, `TXT`, `NS` |
| **HTTP, Statusy i TLS** | [`http-https-and-tls.md`](notes/http-https-and-tls.md) | Metody i idempotentność HTTP, kody `4xx`/`5xx`, HTTP/1.1–3, TLS Handshake, mTLS |
| **Proxy, LB, CORS i gRPC** | [`reverse-proxy-lb-cors-grpc.md`](notes/reverse-proxy-lb-cors-grpc.md) | Reverse Proxy, L4 vs L7 Load Balancer, CORS preflight, REST vs gRPC |
| **Docker vs VM** | [`docker-vs-virtual-machines.md`](notes/docker-vs-virtual-machines.md) | Hypervisor/Guest OS vs `namespaces`/`cgroups`, multi-stage Dockerfile, Compose |
| **Podstawy Linuxa** | [`linux-basics-for-backend.md`](notes/linux-basics-for-backend.md) | `ps`/`htop`/`df`/`ss`/`curl`/`dig`, `SIGTERM` vs `SIGKILL`, `ulimit -n` |

### Zadania praktyczne (`exercises/` — 1 zadanie = 1 plik)
* [`01-dns-and-tls-terminal-inspection.md`](exercises/01-dns-and-tls-terminal-inspection.md)
* [`02-multistage-dockerfile-and-compose.md`](exercises/02-multistage-dockerfile-and-compose.md)
* [`03-http-client-timeouts-java-kotlin.md`](exercises/03-http-client-timeouts-java-kotlin.md)

### Quizy interaktywne (`quizzes/`)
* [`quiz-networking-http-dns.md`](quizzes/quiz-networking-http-dns.md)
* [`quiz-docker-vm-linux.md`](quizzes/quiz-docker-vm-linux.md)
