# Technical assessment profile

## Delivery workflow

1. Read the brief, data dictionary, deadlines, tool restrictions and AI rules. Distinguish explicit obligations, inferences and open questions.
2. Build a matrix linking requirement → priority → task → evidence → verification → status. Reserve delivery time before allocating the experiment budget.
3. Complete mandatory requirements, check quality, add differentiators and then consider extras. Apply integrity controls at every level.
4. Run notebooks end to end and test training and inference in a clean clone. Trace published numbers to identifiable artifacts.
5. Submit only permitted files. Prepare for technical and business questions. Cover discarded alternatives, risks, limitations, metric interpretation and any required AI usage log.

| Example | Priority | Expected evidence | Check |
|---|---|---|---|
| REQ-001 EDA | Mandatory | Notebook | Runs from scratch |
| REQ-002 Training | Mandatory | CLI and model | Rebuilds in a clean environment |
| REQ-003 Architecture | As specified | PDF | Meets required format and scope |
| REQ-004 Monitoring | Differentiator | Report | Detects simulated degradation |

## Lessons from the pricing case

The original project combined Spec Kit and six CRISP-DM roles. Its workflow covered constitution, specification, clarifications, planning, tasks, implementation, analysis and convergence. The first iteration built the pipeline. A subsequent iteration expanded business analysis, tracking and orchestration. Another spec covered the report and presentation. Implementation and review spanned different AI clients.

| Finding | Regression case for the harness |
|---|---|
| Hardcoded references to the first spec | Switch specs and verify dynamic resolution in each adapter |
| Prices in free text | Inject target proxies and require detection |
| Ordinal bands | Measure error distance, quadratic weighted kappa, recall per band and cost |
| Default configuration | Compare effective and declared parameters |
| Original 20% test set inspected, then split into 10% evaluation and 10% simulation | Inherit exposure and block claims of independent evaluation |
| Promotion through a registry and local copy | Simulate concurrent registrations, copy failure and recovery. Check the served version |
| Approval by date | Replace the approved candidate and require new authorization |

The harness preserves the methodological lessons. The datasets, private documents, models and assessment deliverables remain in the original project.
