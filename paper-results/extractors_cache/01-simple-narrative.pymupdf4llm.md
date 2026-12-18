# **Enterprise Zero-Trust AI Data Governance Policy** 

## **Contents** 

|**1. Purpose and Scope........................................................... 3**|
|---|
|**2. Cryptographic Controls.................................................... 3**|
|**3. Gateway Enforcement & Audit......................................... 3**|



Meridian Enterprise Security Policy POL-SEC-401 | 1. Purpose and Scope | **3** 

### **1. Purpose and Scope** 

All enterprise PDFs consumed by autonomous AI agents or RAG pipelines MUST embed a cryptographically verifiable canonical semantic layer to prevent parser divergence and layout truncation. 

#### **Important:** 

Ingestion gateways MUST enforce `VERIFY -> TRUST -> LLM INGEST` ; unverified PDFs MUST be quarantined. 

- Engineering: 

   - Refinery pump manuals and maintenance tolerances 

- Legal & Platform: 

   - Master Service Agreements and RAG indexing workers 

### **2. Cryptographic Controls** 

Signing key pairs are identified by the SHA-256 digest of their SPKI public key ( `key_id` ): 

**1.** Production root signing keys rotate every 365 days or within 4 hours of suspected compromise. 

**2.** Revoked `key_id` entries propagate to verification gateways within 15 minutes. 

#### **Warning:** 

Publishers MUST NEVER embed private signing keys inside PDF metadata or `/AF` streams. 

### **3. Gateway Enforcement & Audit** 

The verification state machine emits four deterministic terminal states: `TRUSTED` , `REJECTED` , `TRUST_REVOKED` , and `CONTROLLED_FALLBACK` . Audit logs capturing timestamp, `doc_id` , `key_id` , and verdict MUST be retained for seven years. 

