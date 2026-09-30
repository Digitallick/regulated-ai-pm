# Exporting deterministic checks to attestor

[attestor](https://github.com/Digitallick/attestor) runs deterministic compliance checks on LLM outputs (citation grounding, uncited facts, phantom citations, personal data, required disclosures, prohibited language) and writes a tamper-evident audit log. When the eval plan has failure categories that a rule can catch, express them as an `attestor.yaml` policy so they run in CI and in production.

Map failures to checks:

| Failure category | attestor check |
|---|---|
| Invented figures, unsupported claims | `citation_grounding` |
| Factual statements with no source | `citation_coverage` |
| Citations to sources that do not exist | `phantom_citation` |
| Personal data in output | `pii_leak` |
| Missing disclaimers | `required_disclosures` |
| Promissory or exaggerated wording | `prohibited_language` |

Example policy for client-facing financial content:

```yaml
pack: finance
checks:
  citation_grounding:
    support_threshold: 0.7
  required_disclosures:
    severity: block
    phrases:
      - label: Not investment advice
        pattern: "not (?:intended as )?investment advice"
  prohibited_language:
    extra_terms: ["can't miss", "sure bet"]
audit:
  path: .attestor/audit.jsonl
```

Keep the LLM judge for judgement calls (tone, whether a summary is fair and balanced) and let the deterministic checks carry the rules.
