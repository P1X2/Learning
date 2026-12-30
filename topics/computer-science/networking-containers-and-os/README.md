# Sieci, Domeny, Kontenery (Docker) i Podstawy Linuxa

Fundamenty infrastrukturalne wymagane na rozmowach backendowych — atomowe notatki, osobne ćwiczenia oraz interaktywne quizy.

---

## Struktura działu

* **[Roadmapa i śledzenie postępów](roadmap.md)**

### Baza wiedzy (`notes/` — 1 pojęcie = 1 plik)
| Temat | Plik | Zakres |
| :--- | :--- | :--- |
| **IP, Porty, TCP vs UDP** | [`01-tcp-udp-ip-and-ports.md`](notes/01-tcp-udp-ip-and-ports.md) | `localhost` vs `0.0.0.0`, zakresy prywatne, TCP 3-way handshake vs UDP |
| **DNS i Domeny** | [`02-dns-and-domains.md`](notes/02-dns-and-domains.md) | Rozwiązywanie nazw, TTL, rekordy `A`, `AAAA`, `CNAME`, `MX`, `TXT`, `NS` |
| **HTTP, Statusy i TLS** | [`03-http-https-and-tls.md`](notes/03-http-https-and-tls.md) | Metody i idempotentność HTTP, kody `4xx`/`5xx`, HTTP/1.1–3, TLS Handshake, mTLS |
| **Proxy, LB, CORS i gRPC** | [`04-reverse-proxy-lb-cors-grpc.md`](notes/04-reverse-proxy-lb-cors-grpc.md) | Reverse Proxy, L4 vs L7 Load Balancer, CORS preflight, REST vs gRPC |
| **Podstawy Linuxa** | [`05-linux-basics-for-backend.md`](notes/05-linux-basics-for-backend.md) | `ps`/`htop`/`df`/`ss`/`curl`/`dig`, `SIGTERM` vs `SIGKILL`, `ulimit -n` |
| **Docker vs VM** | [`06-docker-vs-virtual-machines.md`](notes/06-docker-vs-virtual-machines.md) | Hypervisor/Guest OS vs `namespaces`/`cgroups`, multi-stage Dockerfile, Compose |

### Zadania praktyczne (`exercises/` — 1 zadanie = 1 plik)
* [`02-03-dns-and-tls-terminal-inspection.md`](exercises/02-03-dns-and-tls-terminal-inspection.md)
* [`03-http-client-timeouts-java-kotlin.md`](exercises/03-http-client-timeouts-java-kotlin.md)
* [`06-multistage-dockerfile-and-compose.md`](exercises/06-multistage-dockerfile-and-compose.md)

### Quizy interaktywne (`quizzes/`)
* [`01-04-quiz-networking-http-dns.md`](quizzes/01-04-quiz-networking-http-dns.md)
* [`05-06-quiz-docker-vm-linux.md`](quizzes/05-06-quiz-docker-vm-linux.md)
