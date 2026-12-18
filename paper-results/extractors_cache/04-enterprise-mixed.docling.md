## Verifiable PDF-AI Trust Fabric: Enterprise Technical Specification v1.0

## Contents

| 1. Four-Layer PDF/A-3 Trust Architecture............................3                                                                     |
|-------------------------------------------------------------------------------------------------------------------------------------------|
| 2. Gateway Verification API & Payload Contracts.................4                                                                         |
| 3. Cryptographic Binding, Equivalence & Threat Model..................................................................................6   |
| 4. Gateway State Machine & Semantic Negotiation Rules...................................................................................8 |
| 5. CI/CD Attestation, Key Management & Telemetry                                                                                          |

Budgets.............................................................................10

## 1. Four-Layer PDF/A-3 Trust Architecture

Architectural specification for deterministic DITA-to-Markdown canonicalization, PDF/A-3 Associated Files packaging, and asymmetric verification.

## 1.1 Eliminating Heuristic Extraction Divergence

Conventional enterprise RAG pipelines treat PDF as a semantic container despite its design as a 2D visual page-description format. Across widely deployed Python extractors such as pypdf, pdfplumber, and PyMuPDF, bounding-box heuristics introduce structural drift on multi-row table headers, split floating footnotes across page boundaries, and inject running headers and page numbers directly into semantic token streams.

The pdf-ai-trust architecture resolves this ambiguity by serializing the Canonical AI Layer directly from DITA-OT's pre-layout resolved XML (\_MERGED.xml) and binding it to the rendered PDF/A-3 human layer via SHA-256 and Ed25519 signatures, as illustrated in Figure 1: Figure 1.1: Four-Layer PDF/A-3 Associated File Packaging Architecture on page 3.

Figure 1: Figure 1.1: Four-Layer PDF/A-3 Associated File Packaging Architecture

<!-- image -->

## 1.2 Associated File (/AF) Layer Inventory &amp; Multi-Column Notes

Every compliant PDF/A-3 output embeds four logical layers inside the Document Catalog /AF array with explicit ISO 19005-3 /AFRelationship entries 1 :

Table 1: Table 1.1: PDF/A-3 Document Catalog Associated File Specification

| Embedded - Artifact   | PDF/A-3 Catalog Binding - MIME Media Type   | PDF/A-3 Catalog Binding - / AFRelationship   | Hash Target            | Operational Purpose               |
|-----------------------|---------------------------------------------|----------------------------------------------|------------------------|-----------------------------------|
| canonical-ai.md       | text/markdown                               | /Alternative                                 | canonical_layer_sha256 | Authoritative LLM- ready Markdown |

1 ISO 19005-3:2012 Section 6.8 requires every EmbeddedFile stream referenced in /AF to carry an explicit /AFRelationship key (/Alternative, /Data, /Source, or /Supplement) and valid MIME /Subtype.

| Embedded - Artifact        | PDF/A-3 Catalog Binding - MIME Media Type   | PDF/A-3 Catalog Binding - / AFRelationship   | Hash Target      | Operational Purpose             |
|----------------------------|---------------------------------------------|----------------------------------------------|------------------|---------------------------------|
| integrity- record.json     | application/json                            | /Data                                        | Signed Payload   | Cross-layer SHA-256 bindings    |
| integrity- record.sig      | application/octet- stream                   | /Data                                        | Detached Ed25519 | 64-byte raw / base64 signature  |
| negotiation- manifest.json | application/json                            | /Data                                        | manifest_sha256  | Schema & capability enforcement |

<!-- image -->

<!-- image -->

Table 2: Table 1.2: Dual-Column Implementation Notes for Producers vs. Consumers

| Producer Pipeline Invariants (Build- Time)                                                                                                              | Consumer Gateway Invariants (Ingest- Time)   | Consumer Gateway Invariants (Ingest- Time)                                                                                                           |
|---------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| Important: Always derive canonical-ai.md from _MERGED.xml prior to FO pagination so page headers, footers, and soft hyphens never enter canonical text. |                                              | Warning: Consumers MUST reject any PDF whose Ed25519 signature verifies against an untrusted key_id not present in the gateway's pinned trust store. |
| Tip: Configure Apache FOP with embedded TrueType fonts and sRGB ICC output intents to preserve strict PDF/A-3b archival conformance.                    |                                              | CAUTION: Under REJECT_ON_MISMATCH, missing capability flags MUST halt ingestion before passing tokens to any LLM context window.                     |

## 2. Gateway Verification API &amp; Payload Contracts

REST/Python gateway contracts, integrity record schema, negotiation manifest format, and reference client usage.

## 2.1 Integrity Record &amp; Manifest Wire Schemas

The embedded integrity-record.json payload binds all document layers using lowercase hexadecimal SHA-256 digests serialized with sorted keys and UTF-8 encoding without BOM 2 :

```
{ "schema_version": "1.0.0", "doc_id": "SPEC-AIT-100-REV1", "generated_utc": "2026-12-17T17:50:00Z", "visible_text_sha256": "8f4b2c...e19a", "canonical_layer_sha256": "3d91a0...7c42",
```

2 Canonical JSON serialization uses lexicographically sorted keys and compact separators (',',

':') prior to computing manifest\_sha256 and Ed25519 signature bytes.

```
"manifest_sha256": "a17e84...9b01", "whole_document_binding_sha256": "f052d9...6e11", "signature_algorithm": "Ed25519", "key_id": "7a31f8...4d09", "issuer_url": "https://trust.meridian.example/.well-known/ai-trustkeys.json" }
```

The accompanying negotiation-manifest.json declares explicit semantic capabilities required by the downstream parser or LLM ingestion runtime:

```
{ "schema_version": "1.0.0", "supported_versions": ["1.0.0"], "canonical_format": "text/markdown; variant=canonical-dita-v1", "required_capabilities": [ "gfm_tables", "bound_captions", "semantic_footnotes" ], "fallback_policy": "REJECT_ON_MISMATCH" }
```

## 2.2 Python Gateway Reference Integration

Authorized ingestion microservices invoke verify\_pdf\_trust prior to chunking or embedding generation. The snippet below demonstrates capability declaration and strict state handling:

```
from gateway.verify_gateway import VerificationGateway, TrustDecision gateway = VerificationGateway( trusted_public_key_path="keys/ai-trust-public.pem", supported_versions={"1.0.0"}, capabilities={"gfm_tables", "bound_captions", "semantic_footnotes"}, ) result = gateway.verify("out/04-enterprise-mixed/spec.pdf") if result.status == TrustDecision.TRUSTED: ingest_canonical_markdown(result.canonical_markdown) elif result.status == TrustDecision.CONTROLLED_FALLBACK: route_to_schema_upgrade_queue(result.reason) else: raise SecurityError(f"Blocked untrusted PDF: {result.status} ({result.reason})")
```

## 2.3 DITA-OT Publication Invocation

Build pipelines invoke the custom pdf-ai-trust transtype and supply the publisher signing key through Ant property -Dai.trust.private.key or environment variable AI\_TRUST\_PRIVATE\_KEY:

```
export AI_TRUST_PRIVATE_KEY="$(cat /run/secrets/publisher_ed25519.pem)" dita -i test-corpus/04-enterprise-mixed/spec.ditamap \ -f pdf-ai-trust \ -o out/04-enterprise-mixed \ -Dai.trust.issuer.url="https://trust.meridian.example/keys.json"
```

## 2.4 HTTP Ingestion Endpoint &amp; Error Payloads

Enterprise RAG orchestrators deploy the Verification Gateway as a stateless sidecar exposing POST /v1/verify-pdf. When verification fails, the gateway emits an RFC 9457 Problem Details envelope containing deterministic audit diagnostics:

```
{ "type": "https://trust.meridian.example/errors/trust-revoked", "title": "Ed25519 Signature Verification Failed", "status": 403, "detail": "integrity-record.sig invalid for key_id 7a31f8...4d09", "decision": "TRUST_REVOKED", "doc_id": "SPEC-AIT-100-REV1", "latency_ms": 42.6 }
```

Table 3: Table 2.1: DITA-OT Transtype Parameters &amp; Environment Controls

| Property / Variable   | Resolution Priority   | Default   | Operational Behavior                        |
|-----------------------|-----------------------|-----------|---------------------------------------------|
| ai.trust.private.key  | 1 (CLI Override)      | Unset     | Path, raw PEM, or Base64 PKCS#8 Ed25519 key |
| AI_TRUST_PRIVATE_KEY2 | (Env Secret)          | Unset     | CI/CD injected ephemeral or KMS-wrapped key |
| ai.trust.keys.dir     | 3 (Local Fallback)    | ./keys    | Auto-generates gitignored dev keypair       |
| ai.trust.issuer.url   | Optional Metadata     | Omitted   | JWKS / trust registry endpoint URI          |

## 3. Cryptographic Binding, Equivalence &amp; Threat Model

Formal definition of cross-layer SHA-256 binding, Ed25519 signature domains, and adversarial tampering resistance.

## 3.1 Whole-Document Equivalence Binding

To prevent split-brain attacks in which an adversary modifies either the human-readable PDF page stream or the embedded AI Markdown independently, the integrity record binds all three artifacts into a composite digest:

```
H_vis = SHA256(NFKC_WhitespaceCollapse(ExtractVisibleText(PDF))) H_can = SHA256(UTF8_Bytes("canonical-ai.md")) H_man = SHA256(UTF8_Bytes("negotiation-manifest.json")) H_bind = SHA256(ASCII(H_vis || H_can || H_man)) Sig = Ed25519_Sign(SK_publisher, UTF8_Bytes("integrity-record.json"))
```

Because H\_bind concatenates the lowercase hexadecimal digest strings of H\_vis, H\_can, and H\_man without ambiguity (each fixed at 64 ASCII hex characters), a single-byte mutation in any visible glyph, Markdown table cell, or manifest capability invalidates H\_bind immediately.

## 3.2 Adversarial Threat Coverage Matrix

Table 4: Table 3.1: Security Challenge Scenarios &amp; Deterministic Gateway Verdicts

| Challenge ID        | Adversarial - Mutation Vector                               | Verification Signal - Ed25519 Sig   | Verification Signal - SHA-256 Binding   | Terminal - Verdict   |
|---------------------|-------------------------------------------------------------|-------------------------------------|-----------------------------------------|----------------------|
| Baseline Happy Path | Unmodified signed PDF/A-3 artifact                          | Valid                               | Match                                   | TRUSTED              |
| Challenge 1         | Human-visible text altered in page stream                   | Valid (stale record)                | H_vis Mismatch                          | REJECTED             |
| Challenge 2         | Numeric value altered in canonical- ai.md + hash recomputed | Invalid Signature                   | Bypassed by Attacker                    | TRUST_REVOKED        |
| Challenge 3         | Signed manifest declares unsupported schema_version 9.9.0   | Valid                               | Match                                   | CONTROLLED_FALLBACK  |
| Challenge 4         | Consumer lacks required gfm_tables capability               | Valid                               | Match                                   | CONTROLLED_FALLBACK  |

## 3.3 Cryptographic Primitives &amp; Digest Specifications

All digests and signature primitives MUST conform to NIST FIPS 180-4 (SHA-256) and RFC 8032 (PureEdDSA Ed25519). Implementations MUST reject legacy RSA-1024, SHA-1, or malleable ECDSA signatures.

Table 5: Table 3.2: Cryptographic Primitive &amp; Encoding Parameters

| Component              | Algorithm / Standard   | Output Size        | Wire Encoding               |
|------------------------|------------------------|--------------------|-----------------------------|
| Content Digests        | SHA-256 (FIPS 180-4)   | 32 bytes (256-bit) | 64-char lowercase ASCII hex |
| Document Signature     | Ed25519 (RFC 8032)     | 64 bytes (512-bit) | Raw binary stream (/ Data)  |
| Public Key Fingerprint | SHA-256(SPKI DER)      | 32 bytes (256-bit) | key_id lowercase hex        |
| Private Key Custody    | PKCS#8 (RFC 5958)      | 48-byte DER / PEM  | External KMS / Env / keys/  |

3 Fixed-width 64-byte hex concatenation prevents length-extension or boundary-shift ambiguity across the three concatenated hash inputs.

<!-- image -->

## Warning:

Never perform Ed25519 verification against a public key embedded solely inside the untrusted PDF container. Always pin expected key\_id fingerprints in an out-of-band gateway trust store or signed OIDC attestation log.

## 4. Gateway State Machine &amp; Semantic Negotiation Rules

Ordered verification stages, fallback semantics, and capability compatibility tables for heterogeneous AI runtimes.

## 4.1 Ordered Verification Pipeline

The gateway executes cryptographic validation strictly before parsing untrusted semantic content so malformed Markdown or adversarial prompt injections inside an unauthenticated attachment never reach downstream tokenizers, as shown in Figure 2: Figure 4.1: Deterministic VERIFY -&gt; TRUST -&gt; LLM INGEST Gateway State Machine on page 8.

Figure 2: Figure 4.1: Deterministic VERIFY -&gt; TRUST -&gt; LLM INGEST Gateway State Machine

<!-- image -->

## 4.2 Capability &amp; Policy Resolution Matrix

Table 6: Table 4.1: Negotiation Policy Behavior Under Capability &amp; Version Mismatches

| Capability Flag    | Semantic Guarantee                          | Risk if Ignored                       | Fallback Behavior   |
|--------------------|---------------------------------------------|---------------------------------------|---------------------|
| gfm_tables         | Pipe-delimited header/cell preservation     | Row-column misalignment in tolerances | CONTROLLED_FALLBACK |
| bound_captions     | Atomic figure title-to- ID association      | Orphaned captions across page breaks  | CONTROLLED_FALLBACK |
| semantic_footnotes | Inline [^n] anchors paired with definitions | Contractual carve-out omission        | CONTROLLED_FALLBACK |

## Important:

Refer to Table 4: Table 3.1: Security Challenge Scenarios &amp; Deterministic Gateway Verdicts on page 7 and footnote 3 when auditing custom gateway deployments for cross-layer downgrade vulnerabilities.

## 4.3 Deterministic Fallback &amp; Quarantine Protocol

When a consumer declares a subset of required capabilities or encounters an unsupported schema\_version under REJECT\_ON\_MISMATCH, the gateway emits a structured quarantine record and halts LLM token injection. Table 4.2 enumerates every deterministic error classification code emitted by the negotiation engine:

Table 7: Table 4.2: Gateway Verification &amp; Negotiation Error Code Catalog

| Error Code   | Gateway State       | Root Trigger Condition                         | Operator / Consumer Action                 |
|--------------|---------------------|------------------------------------------------|--------------------------------------------|
| AIT-E101     | REJECTED            | Missing /AF catalog array or attachment        | Re-publish document using pdf-ai-trust     |
| AIT-E201     | TRUST_REVOKED       | key_id absent from pinned trust store          | Verify publisher key rotation attestation  |
| AIT-E202     | TRUST_REVOKED       | Ed25519 signature invalid on integrity- record | Escalate to SecOps incident response       |
| AIT-E301     | REJECTED            | visible_text_sha256 divergence detected        | Block ingestion; page stream altered       |
| AIT-E401     | CONTROLLED_FALLBACK | Manifest schema_version unsupported            | Upgrade gateway parser schema module       |
| AIT-E402     | CONTROLLED_FALLBACK | Missing required consumer capability flag      | Enable capability or route to human review |

```
def handle_gateway_result(result): if result.status == TrustDecision.TRUSTED: return chunk_and_index(result.canonical_markdown) audit_log_emit(doc_id=result.doc_id, decision=result.status.value, reason=result.reason) if result.status == TrustDecision.CONTROLLED_FALLBACK: return enqueue_schema_upgrade(result.negotiation_manifest) raise QuarantineSecurityException(result.status.value, result.reason)
```

## 5. CI/CD Attestation, Key Management &amp; Telemetry Budgets

Automated GitHub Actions build pipelines, ephemeral signing key rotation, and latency SLO budgets for production PDF-AI Trust deployments.

## 5.1 Signing Key Resolution Priority

The PDFBox 3.0.8 embedder resolves Ed25519 private signing keys according to a strict three-tier precedence order designed to support both airtight CI secrets and frictionless local developer testing:

1. CLI Override: -Dai.trust.private.key=/path/to/ed25519.pem (or raw PKCS#8 PEM / Base64 string).
2. Environment Secret: AI\_TRUST\_PRIVATE\_KEY injected via CI/CD secret store or Vault sidecar.
3. Local Development Fallback: Auto-generated PKCS#8 Ed25519 keypair persisted under keys/ (excluded via .gitignore).

## 5.2 Production Performance &amp; Overhead Budgets

Table 8: Table 5.1: Target Overhead, Token Efficiency &amp; Verification Latency SLOs

| Metric / SLO Dimension                | Target Threshold - Nominal SLO   | Target Threshold - Hard Ceiling   | Measurement Method - Tooling   | Measurement Method - Unit   |
|---------------------------------------|----------------------------------|-----------------------------------|--------------------------------|-----------------------------|
| Canonical Token Reduction vs. Raw PDF | >= 12.0                          | N/A                               | tiktoken o200k_base            | %                           |
| PDF Byte Overhead (/ AF Layers)       | <= 8.0                           | 15.0                              | File Size Delta                | %                           |
| Gateway Verification Latency (p95)    | <= 450                           | 1000                              | Wall-clock Timer               | ms                          |
| Cross-Parser Canonical Identity       | 1.000                            | 1.000                             | Jaccard / Levenshtein          | ratio                       |
| Table & Footnote Structural Fidelity  | 100.0                            | 100.0                             | Automated QA Probe             | %                           |

## 5.3 GitHub Actions Multi-Stage Attestation Pipeline

The automated CI/CD pipeline (.github/workflows/ci-ieee-benchmark.yml) executes three sequential verification gates prior to publishing DITA-OT Registry packages and IEEE benchmark artifacts:

```
jobs: build-plugin: runs-on: ubuntu-latest steps: - uses: actions/setup-java@v4 with: { distribution: temurin, java-version: "17" } - run: mvn -f embedder/pom.xml clean package - run: python scripts/package_plugin.py
```

Table 9: Table 5.2: Gateway Telemetry Alerting &amp; Incident Triage Matrix

| Prometheus Counter       | Trigger Threshold    | Severity       | Automated Remediation                       |
|--------------------------|----------------------|----------------|---------------------------------------------|
| ai_trust_revoked_total   | >= 1 event / 5 min   | SEV-1 Critical | Quarantine PDF, page SecOps, preserve hash  |
| ai_trust_rejected_total  | >= 3 events / 10 min | SEV-2 High     | Inspect visible stream drift vs. /AF digest |
| ai_trust_fallback_total  | > 5% of volume       | SEV-3 Warning  | Upgrade consumer parser capabilities        |
| ai_trust_latency_p95_ms> | 450 ms sustained     | SEV-3 Warning  | Scale sidecar replicas or warm JVM cache    |

## Tip:

Export Prometheus metrics with doc\_id and key\_id labels so security operations teams can correlate sudden TRUST\_REVOKED spikes against recent CI key rotations.

## 5.4 DITA-OT Registry Packaging &amp; Reproducible Checksums

Distribution archives published to github.com/dita-ot/registry normalize ZIP entry timestamps and POSIX file permissions prior to computing the release SHA-256 cksum field:

```
[ { "name": "com.bilal.dita.pdf-ai-trust", "vers": "1.0.0", "deps": [ { "name": "org.dita.base", "req": ">=4.0.0" }, { "name": "org.dita.pdf2", "req": ">=4.0.0" } ], "license": "Apache-2.0" } ]
```

Every CI run validates that the packaged com.bilal.dita.pdf-ai-trust.zip checksum matches the registry manifest entry prior to executing the integration matrix and uploading IEEE empirical evaluation artifacts.

## 5.5 Immutable Gateway Audit Event Schema

Every VerificationGateway.verify() invocation emits a structured JSON audit record persisted to write-once compliance storage for seven-year regulatory retention:

```
{ "timestamp_utc": "2026-12-17T17:52:10Z", "doc_id": "ai-trust-enterprise-spec", "key_id": "9e5c4edc246cdd1efb4d6ebebb5b2c4587d7859c7da17cb515ce924f6a5610db", "whole_document_binding_sha256": "bbed0b7798931821c4a64416efbee45b3cc485b33b9b0ada53e0f1f0aee135d1", "decision": "TRUSTED", "schema_version": "1.0.0", "latency_ms": 42.15 }
```

## Important:

Audit records MUST capture the exact key\_id and whole\_document\_binding\_sha256 values even when a document is rejected under TRUST\_REVOKED or REJECTED.