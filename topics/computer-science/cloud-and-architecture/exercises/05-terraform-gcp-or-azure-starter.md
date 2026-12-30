# Zadanie 05: Podstawy Terraforma (GCP lub Azure)

**Dziedzina:** Infrastructure as Code (Terraform)

---

## Treść
Utwórz w lokalnym folderze ćwiczeniowym prosty projekt Terraforma opisujący infrastrukturę dla jednego mikroserwisu backendowego (wybierz **GCP** albo **Azure** — nie musisz mieć płatnego konta, wystarczy przejść `terraform init`, `terraform validate` i podejrzeć składnię/plan lub uruchomić przeciwko darmowemu LocalStack/testom).

## Wymagania
1. Zdefiniuj pliki `providers.tf`, `variables.tf`, `main.tf`, `outputs.tf`.
2. Zadeklaruj w `main.tf`:
   * **Wariant GCP:** `google_storage_bucket` (na faktury) + `google_pubsub_topic` + `google_pubsub_subscription` z `dead_letter_policy`.
   * **Wariant Azure:** `azurerm_resource_group` + `azurerm_storage_account` + `azurerm_servicebus_namespace` + `azurerm_servicebus_queue`.
3. Dodaj blok `terraform { backend "gcs" { ... } }` (lub `"azurerm"`) jako komentarz/wzór i wyjaśnij w notatce własnymi słowami, dlaczego plik `.tfstate` nie powinien leżeć lokalnie ani w Gicie.
