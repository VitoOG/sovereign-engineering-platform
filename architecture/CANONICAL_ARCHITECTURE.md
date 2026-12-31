# Canonical System Architecture

Artifact Type: SPEC (canonical system architecture reference)
Maturity Status: DESIGN

## Core Position

This repository documents systems engineering capability across physical, digital, and decision layers.

Main thesis:

- Complex real-world systems are cybernetic systems constrained by physics, resources, information, authority, and law.
- AI is a reasoning and orchestration layer, not uncontrolled physical authority.

## Canonical Pipeline

Authoritative, detailed version with telemetry taxonomy and feedback flow: [architecture/cps/CPS_CONTROL_LOOP.md](cps/CPS_CONTROL_LOOP.md). This diagram is a summary only and must not be treated as an alternate definition.

```mermaid
flowchart LR
    subgraph OBSERVATION["OBSERVATION"]
        direction TB
        A[PHYSICAL WORLD] --> B[SENSORS] --> C[ACQUISITION] --> D[VALIDATION] --> E[STATE ESTIMATION]
    end

    subgraph CONTROL["DETERMINISTIC CONTROL"]
        direction TB
        F[DETERMINISTIC CONTROL] --> G[ACTUATION]
    end

    subgraph KNOWLEDGE["KNOWLEDGE"]
        direction TB
        H[KNOWLEDGE / OBSERVATORY] --> I[LOCAL AI]
    end

    subgraph DECISION["ENGINEERING DECISION"]
        direction TB
        J[ENGINEERING DECISION] --> K[POLICY VALIDATION] --> L[EVOLUTION]
    end

    OBSERVATION -->|validated state| CONTROL
    CONTROL -->|physical feedback| OBSERVATION
    OBSERVATION -.telemetry.-> KNOWLEDGE
    CONTROL -.telemetry.-> KNOWLEDGE
    KNOWLEDGE --> DECISION
    DECISION -->|policy decision| CONTROL
```

## Foundation to Evidence Stack

```mermaid
flowchart LR
    subgraph FOUNDATION["FOUNDATION"]
        direction TB
        F0[FOUNDATION] --> F1[FUNDAMENTAL LAWS] --> F2[SYSTEM MODEL]
    end

    subgraph ENGINEERING["ENGINEERING"]
        direction TB
        F3[ARCHITECTURE] --> F4[ENGINEERING] --> F5[IMPLEMENTATION]
    end

    subgraph ASSURANCE["ASSURANCE"]
        direction TB
        F6[MEASUREMENT] --> F7[EVIDENCE] --> F8[EVOLUTION]
    end

    FOUNDATION --> ENGINEERING --> ASSURANCE
```

## Authority Separation

Detailed contract: [architecture/security/AI_AUTHORITY_CONTRACT.md](security/AI_AUTHORITY_CONTRACT.md).

```mermaid
flowchart TB
    subgraph DECISION["RECOMMENDATION AND POLICY"]
        direction LR
        AI[AI / Agent] --> R[Recommendation] --> V[Validation] --> P[Policy]
    end

    subgraph EXECUTION["DETERMINISTIC EXECUTION"]
        direction LR
        C[Deterministic Control] --> E[Firmware / PLC / Edge] --> A[Actuators]
    end

    DECISION -->|authorized request| EXECUTION
```

Critical rule:

- No uncontrolled LLM to GPIO/relay/dosing/pump path.

## CPS Runtime Model

Superseded by [architecture/cps/CPS_CONTROL_LOOP.md](cps/CPS_CONTROL_LOOP.md); retained here only as a compact summary consistent with that document.

```mermaid
flowchart TB
    subgraph PHYSICAL["PHYSICAL OBSERVATION"]
        direction LR
        PW[Physical World] --> S[Sensors] --> AQ[Acquisition] --> VA[Validation]
    end

    subgraph CONTROL["LOCAL CONTROL"]
        direction LR
        ST[State Estimation] --> CT[Deterministic Control] --> AC[Actuators]
    end

    subgraph KNOWLEDGE["KNOWLEDGE PIPELINE"]
        direction LR
        TM[State Telemetry] --> KN[Knowledge] --> RG[RAG] --> LA[Local AI]
    end

    subgraph GOVERNANCE["DECISION AND AUTHORITY"]
        direction LR
        ED[Engineering Decision] --> CV[Policy Validation] --> CP[Approved Command]
    end

    PHYSICAL -->|validated measurements| CONTROL
    CONTROL -->|actuation and feedback| PHYSICAL
    CONTROL -.telemetry.-> KNOWLEDGE
    KNOWLEDGE --> GOVERNANCE
    GOVERNANCE -->|approved command| CONTROL
```

## Layer Contracts

Full per-layer contracts (responsibility, inputs, outputs, state ownership, authority, failure behavior, recovery responsibility, evidence): [architecture/LAYER_CONTRACTS.md](LAYER_CONTRACTS.md).

- L0 Physical
- L1 Embedded
- L2 Edge
- L3 Network
- L4 Data/Knowledge
- L5 Intelligence
- L6 Evolution

## Reliability Contract

Full model with failure classes, detection sources, and per-stage contracts: [architecture/reliability/FAILURE_AND_RECOVERY_MODEL.md](reliability/FAILURE_AND_RECOVERY_MODEL.md).

```mermaid
flowchart LR
    D[DETECT] --> I[ISOLATE]
    I --> G[DEGRADE]
    G --> R[RECOVER]
    R --> V[VERIFY]
```

## Observability Model

```mermaid
flowchart TB
    subgraph LOCAL["LOCAL SPATIAL HIERARCHY"]
        direction LR
        D[DEVICE] --> Z[ROOM / ZONE] --> B[BUILDING]
    end

    subgraph CIVIC["CIVIC SPATIAL HIERARCHY"]
        direction LR
        F[FACILITY] --> DI[DISTRICT] --> C[CITY]
    end

    subgraph OBSERVABILITY["OBSERVABILITY AND RECOVERY"]
        direction LR
        O[OBSERVATORY] --> SS[SYSTEM STATE] --> W[WATCHDOG] --> FD[FAILURE DETECTION] --> RC[RECOVERY]
    end

    LOCAL --> CIVIC
    LOCAL --> OBSERVABILITY
    CIVIC --> OBSERVABILITY
```

Observability is a state-construction mechanism, not only a dashboard.

## Evidence and Claim Discipline

Full model: [architecture/evidence/EVIDENCE_MODEL.md](evidence/EVIDENCE_MODEL.md).

Allowed Maturity Status values (never mixed with Artifact Type values such as POLICY, PLACEHOLDER, FLAGSHIP ARCHITECTURE):

- CONCEPT
- HYPOTHESIS
- DESIGN
- IMPLEMENTATION
- EXPERIMENT
- MEASURED
- VERIFIED
- [UNRESOLVED_SPEC: Requires Hardware/Code Verification]

Epistemic hierarchy:

```mermaid
flowchart TB
    subgraph RESEARCH["RESEARCH"]
        direction LR
        I[IDEA] --> C[CONCEPT] --> H[HYPOTHESIS] --> D[DESIGN]
    end

    subgraph DELIVERY["DELIVERY"]
        direction LR
        IM[IMPLEMENTATION] --> EX[EXPERIMENT] --> M[MEASUREMENT] --> E[EVIDENCE]
    end

    subgraph OUTCOME["OUTCOME"]
        direction LR
        VR[VALIDATED RESULT] --> EK[ENGINEERING KNOWLEDGE]
    end

    RESEARCH --> DELIVERY --> OUTCOME
```

## Navigation

- [Foundations](../docs/foundations/README.md)
- [Canonical terminology](../docs/foundations/TERMINOLOGY.md)
- [System architecture domain map](README.md)
- [Layer contracts](LAYER_CONTRACTS.md)
- [CPS / CEA / CPBS](cps/README.md)
- [Edge and data architecture](data/README.md)
- [Intelligence architecture](intelligence/README.md)
- [Knowledge architecture](knowledge/README.md)
- [Security architecture](security/README.md)
- [Reliability and recovery](reliability/FAILURE_AND_RECOVERY_MODEL.md)
- [Evidence model](evidence/EVIDENCE_MODEL.md)
- [Traceability](TRACEABILITY.md)
- [Projects](../projects/README.md)
- [Case studies](../case-studies/README.md)
- [Evidence records](../evidence/README.md)
- [Machine-readable schemas](../schemas/README.md)
