# Incident workflow

```mermaid
flowchart TD
    A[Prometheus scrapes Windows metrics] --> B{Alert condition met?}
    B -- No --> A
    B -- Yes --> C[Alert becomes firing]
    C --> D[Alertmanager routes notification]
    D --> E[Python adapter validates and transforms]
    E --> F[Zammad ticket created or updated]
    F --> G[Administrator investigates]
    G --> H[Apply corrective action]
    H --> I[Verify metrics return to normal]
    I --> J[Document resolution and close ticket]
    J --> A
```

## Example: high CPU
1. A controlled test workload raises CPU usage.
2. Prometheus evaluates the CPU alert rule.
3. Alertmanager sends the firing notification to the adapter.
4. The adapter creates a Zammad ticket with alert name, affected host, severity and description.
5. The administrator investigates the process and applies a safe corrective action.
6. Prometheus observes recovery; the administrator records evidence and resolution notes.

Only generate test load on your own lab machine. Do not stress a production device.
