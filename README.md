# invoice-credit-capacity-receipt

## Français

Repérer un montant avoir qui dépasse le solde de référence.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m invoice_credit_capacity_receipt examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Repérer un montant avoir qui dépasse le solde de référence

### Limites

Entrées locales bornées. Les résultats portent sur les données fournies.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Find credit amounts exceeding the reference balance.

Synthetic data; no network access or secret required.

```sh
python -m invoice_credit_capacity_receipt examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Find credit amounts exceeding the reference balance

### Limits

Bounded local inputs. Results apply to the supplied data.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Detectar abonos que superan el saldo de referencia.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m invoice_credit_capacity_receipt examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Detectar abonos que superan el saldo de referencia

### Límites

Entradas locales acotadas. Resultados aplicables a los datos proporcionados.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://docs.peppol.eu/poacc/billing/3.0/2026-Q4/release-notes/
