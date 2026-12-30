---
title: Kubernetes — podstawowe obiekty dla backendowca (Pod, Deployment, Service, Ingress)
topic: computer-science
tags:
  - kubernetes
  - cloud-native
  - devops
updated: 2026-12-30
---

# Kubernetes: Podstawowe Obiekty

---

## 1. Mapa głównych zasobów K8s

| Obiekt | Co robi? | Kluczowa uwaga |
| :--- | :--- | :--- |
| **Pod** | Najmniejsza jednostka uruchomieniowa (1+ kontenerów dzielących sieć `localhost` i wolumeny) | Pody są tymczasowe (efemeryczne) i zmieniają adres IP po każdym restarcie |
| **Deployment** | Zarządza replikami podów (`replicas: 3`) i aktualizacjami bez przestojów (**Rolling Update**) | Stawia nowe pody, czeka na `Ready`, potem gasi stare |
| **Service** | Stały wirtualny adres IP / nazwa DNS i wewnętrzny Load Balancer przed grupą podów (po etykietach `selector`) | `ClusterIP` (wewnętrzny w klastrze), `LoadBalancer` / `NodePort` |
| **Ingress / Gateway** | Wystawia ruch HTTP/HTTPS z internetu do odpowiednich `Service` po domenie lub ścieżce `/api/*` | Tu zazwyczaj odbywa się **TLS Termination** |
| **ConfigMap / Secret** | Konfiguracja wstrzykiwana jako zmienne środowiskowe lub pliki poza obrazem Dockera | `Secret` w K8s jest domyślnie tylko w base64 (warto szyfrować etcd lub używać Vault / Cloud Secret Manager) |
