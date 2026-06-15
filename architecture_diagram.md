# AgentProbe Architecture

```mermaid
flowchart LR
    D["Developer defines trust scenarios"] --> H["AgentProbe Harness"]
    H --> R["Scenario Runner"]
    R --> A["Agent Under Test v1/v2"]
    A --> M["Splunk MCP Tools"]
    M --> Q["splunk_run_query"]
    M --> S["saia_generate_spl"]
    Q --> G["index=agentgate"]
    S --> Q
    A --> E["Decision + evidence capture"]
    E --> J["Local Fusion Judge Panel"]
    J --> J1["Security/SOC judge"]
    J --> J2["Splunk/tooling judge"]
    J --> J3["Evidence/policy judge"]
    J --> C["Consensus verdict"]
    C --> P["agentprobe_runs / agentprobe_scores"]
    C --> X["Regression diff v1 vs v2"]
    P --> B["Dashboard Studio scorecard"]
    X --> B
    C --> W["Next.js + HTML report"]
```
