## Cross-Border Cloud Infrastructure Master Services Agreement &amp; Regulatory Addendum

## Contents

| 1. Availability Commitments, SLA Credits & Escrow Architecture........................................................................3                                          |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2. Limitation of Liability, Super-Caps & Indemnification.................................................................. 4 3. Sovereign Data Residency, Subprocessors & Breach |

Notification.........................................................................5

## 1. Availability Commitments, SLA Credits &amp; Escrow Architecture

Contractual uptime guarantees, exclusions, and automated compliance telemetry escrow flows.

## 1.1 Monthly Availability Guarantee

Provider warrants a Monthly Uptime Percentage of not less than 99.99% 1 across all Tier-0 Sovereign Compute Regions during each calendar billing cycle. Downtime is measured in continuous 60-second synthetic probe intervals from three geographically independent telemetry collectors.

If Monthly Uptime falls between 99.90% and 99.99%, Customer is entitled to a 10% Service Credit; between 99.00% and 99.89%, a 25% Service Credit; and below 99.00%, a 50% Service Credit 2 applied automatically to the subsequent invoice.

## 1.2 Cryptographic Audit Evidence Escrow

To prevent post-incident alteration of compliance logs, all SOC-2 Type II and DORA operational resilience evidence packages are hashed, signed, and deposited into an immutable dual-custody escrow architecture as depicted in Figure 1: Figure 1.1: DualCustody Regulatory Evidence Escrow &amp; Verification Flow on page 3.

Figure 1: Figure 1.1: Dual-Custody Regulatory Evidence Escrow &amp; Verification Flow

<!-- image -->

1 Monthly Uptime Percentage excludes Scheduled Maintenance Windows announced at least 14 calendar days in advance and Force Majeure outages exceeding 72 consecutive hours as defined in Section 3.2.

2 Aggregate Service Credits awarded within any single fiscal quarter shall not exceed 35% of total committed annual platform fees unless caused by willful breach of Section 2.1.

## 2. Limitation of Liability, Super-Caps &amp; Indemnification

Financial liability tiers, regulatory penalty carve-outs, and third-party intellectual property indemnification.

## 2.1 Standard Liability Cap and Super-Cap Exceptions

Except for Super-Cap Claims, each party's aggregate cumulative liability arising out of or related to this Agreement shall not exceed 1.5x the fees actually paid by Customer during the twelve (12) months immediately preceding the first event giving rise to liability.

For Data Breach and Regulatory Fine Super-Cap Claims under GDPR Article 83 and EU DORA Article 28, Provider's aggregate liability increases to 3.0x trailing twelve-month fees or EUR 12,500,000, whichever is greater 4 .

Figure 2: Figure 2.1: Contractual Liability Escalation Waterfall Across Claim Categories

<!-- image -->

## 2.2 Notice and Defense Control

Indemnified claims require written notice within fifteen (15) business days of receipt, subject to the SLA remedies outlined in 1.1 Monthly Availability Guarantee on page 3 and the statutory carve-out in 3 . Failure to provide timely notice relieves the indemnifying party solely to the extent materially prejudiced.

3 Under German and French statutory mandatory law, nothing in this Clause limits liability for gross negligence (grobe Fahrlaessigkeit), willful misconduct, or bodily injury.

4 The EUR 12,500,000 absolute floor applies strictly to Production Tier-0 Sovereign workloads covered by an executed Data Processing Addendum (DPA-2027-REV3).

## 3. Sovereign Data Residency, Subprocessors &amp; Breach Notification

Jurisdictional pinning, cryptographic customer-managed keys (CMK), and mandatory incident notification timelines.

## 3.1 Jurisdictional Data Pinning

All Customer Content, derived embeddings, and audit logs MUST remain encrypted at rest using AES-256-GCM Customer-Managed Keys (CMK) hosted exclusively within Frankfurt (eu-central-1) and Zurich (eu-zurich-1) HSM clusters 5 . Cross-border replication outside the European Economic Area (EEA) or Switzerland is strictly prohibited without prior signed authorization.

## 3.2 Incident Notification &amp; Subprocessor Objection

Provider shall notify Customer's Chief Information Security Officer within twenty-four (24) hours 6 of confirming any Security Incident impacting Customer Content. Provider MUST give at least forty-five (45) calendar days' advance written notice before onboarding any new Material Subprocessor, during which Customer may terminate affected workloads without early termination penalty.

5 All HSM partitions MUST maintain active FIPS 140-3 Level 3 and Common Criteria EAL4+ certification throughout the Subscription Term.

6 The 24-hour notification clock commences upon confirmed unauthorized access or reasonable suspicion by Provider's SOC triage lead, enabling Customer to meet the 72-hour GDPR Article 33 supervisory filing deadline.