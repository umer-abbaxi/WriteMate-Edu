# Dataset Semantic Quality Review

**Audit date:** 2026-12-02  
**Records audited:** 300 (CSV rows 2-301)

Every record was reviewed for intent fit, Roman Urdu normalization, reference-message fidelity, and input naturalness. All 300 records remain marked `synthetic`. Following the human decision below, rows 3, 4, 5, 8, 9, 11, and 13 are marked `human_review_approved`; all other review statuses are unchanged. No input, normalized text, intent, reason, key information, or reference message was changed as part of this approval update.

## Findings by category

### Intent correctness

The human review decision for rows **3, 4, 5, 8, 9, 11, and 13** is **APPROVED** under these clarified intent definitions:

| Intent | Clarified definition |
| --- | --- |
| `assignment_extension` | Includes assignment deadline requests, completion delays, submission difficulties, and late-submission notifications. |
| `attendance_request` | Includes attendance shortage, attendance correction, absence notifications, and attendance consideration requests. |
| `academic_clarification` | Includes questions about lectures, topics, assignments, and academic concepts. |
| `academic_reply` | Includes academic acknowledgements, confirmations, and responses. |

Rows 3, 4, 5, and 8 are approved as assignment-completion or submission-delay/difficulty examples; rows 9, 11, and 13 are approved as attendance-related absence notifications. These definitions do not require adding a request that is absent from an original message. The seven intent labels and message fields remain unchanged.

### Normalization correctness

No clear meaning-changing Roman Urdu normalization errors were found. Common spelling corrections preserve the source meaning. Some generated English variants had corrupted words copied into `normalized_text`; those clear typos were corrected alongside `input_text`.

### Meaning preservation

Reference messages were corrected on rows **3, 4, 5, 8, 9, 11, 13, 20, and 21** during the earlier semantic audit. Those changes remove unsupported requests, added rationale, or extra thanks. The subsequent human decision approved the seven flagged intent assignments under the clarified definitions; no message text was changed during that approval update.

### Naturalness

The generated block, rows **27-301**, contains many near-identical paraphrases and recurring wrappers such as “Quick question,” “Just checking,” “Quick update,” and “Just confirming.” It is synthetic and noticeably template-driven, so it should not be treated as naturally diverse student language. Clear malformed variants were corrected, but plausible yet repetitive examples were not rewritten wholesale.

Specific defects corrected include:

- Broken submission phrasing such as “turn in it,” “hand in it,” “turn inting,” and “hand inting”: rows **37-38, 49-50, 65-66, 69-70, 77-78, 209-210**.
- Corrupted “attendance” substitutions and related malformed attendance wording: rows **97-98, 105-106, 113-114, 117-118, 121-122, 125-126, 129-130, 133-134, 137-138, 141-142, 145-146, 149-150, 153-154, 157-158, 161-162**.
- Apostrophe characters rendered as question marks: rows **111-114, 135-138, 151-154, 179-182, 263-266, 291-294**.
- Mismatched “Sir” openers when the message addresses “Ma'am”: rows **236-238, 244-246, 252-254, 260-262, 272-274, 280-282, 288-290, 296-298**.
- Other clear wording/encoding issues, including the chapter range in key information: rows **130, 199-202, 254, 262, 281-282**.

## Records corrected

**97 records** were corrected. CSV row numbers (ranges are inclusive):

**3-5, 8-9, 11, 13, 20-21, 37-38, 49-50, 65-66, 69-70, 77-78, 97-98, 105-106, 111-114, 117-118, 121-122, 125-126, 129-130, 133-138, 141-142, 145-146, 149-154, 157-158, 161-162, 179-182, 199-202, 209-210, 236-238, 244-246, 252-254, 260-266, 272-274, 280-282, 288-294, 296-298.**

## Follow-up: validator's 12 highly similar pairs

The pairs below were reproduced using the validator's same-intent `SequenceMatcher` threshold of 0.92 before the revisions in this section. All have the same intent within each pair, so none is a cross-intent conflict. Each was an almost duplicate: the core message was repeated with only a short conversational prefix added or removed.

| Pair (CSV rows) | Intent | Classification | Input messages |
| --- | --- | --- | --- |
| 112 & 114 | `attendance_request` | Almost duplicate | **112:** Sir, I missed Monday's class because the bus broke down. Could my attendance be considered?<br>**114:** Just checking: Sir, I missed Monday's class because the bus broke down. Could my attendance be considered? |
| 113 & 114 | `attendance_request` | Almost duplicate | **113:** Quick question: Sir, I missed Monday's class because the bus broke down. Could my attendance be considered?<br>**114:** Just checking: Sir, I missed Monday's class because the bus broke down. Could my attendance be considered? |
| 132 & 133 | `attendance_request` | Almost duplicate | **132:** Ma'am, I missed two lectures because of a family emergency. I want to request consideration for my attendance shortage.<br>**133:** Quick question: Ma'am, I missed two lectures because of a family emergency. I want to request consideration for my attendance shortage. |
| 132 & 134 | `attendance_request` | Almost duplicate | **132:** Ma'am, I missed two lectures because of a family emergency. I want to request consideration for my attendance shortage.<br>**134:** Just checking: Ma'am, I missed two lectures because of a family emergency. I want to request consideration for my attendance shortage. |
| 133 & 134 | `attendance_request` | Almost duplicate | **133:** Quick question: Ma'am, I missed two lectures because of a family emergency. I want to request consideration for my attendance shortage.<br>**134:** Just checking: Ma'am, I missed two lectures because of a family emergency. I want to request consideration for my attendance shortage. |
| 152 & 153 | `attendance_request` | Almost duplicate | **152:** Sir, I missed the first period because of traffic. Could I please receive consideration for that lecture's attendance?<br>**153:** Quick question: Sir, I missed the first period because of traffic. Could I please receive consideration for that lecture's attendance? |
| 152 & 154 | `attendance_request` | Almost duplicate | **152:** Sir, I missed the first period because of traffic. Could I please receive consideration for that lecture's attendance?<br>**154:** Just checking: Sir, I missed the first period because of traffic. Could I please receive consideration for that lecture's attendance? |
| 153 & 154 | `attendance_request` | Almost duplicate | **153:** Quick question: Sir, I missed the first period because of traffic. Could I please receive consideration for that lecture's attendance?<br>**154:** Just checking: Sir, I missed the first period because of traffic. Could I please receive consideration for that lecture's attendance? |
| 160 & 161 | `attendance_request` | Almost duplicate | **160:** Sir, I have an attendance shortage and will attend regularly from next week. please consider my case.<br>**161:** Quick question: Sir, I have an attendance shortage and will attend regularly from next week. please consider my case. |
| 160 & 162 | `attendance_request` | Almost duplicate | **160:** Sir, I have an attendance shortage and will attend regularly from next week. please consider my case.<br>**162:** Just checking: Sir, I have an attendance shortage and will attend regularly from next week. please consider my case. |
| 161 & 162 | `attendance_request` | Almost duplicate | **161:** Quick question: Sir, I have an attendance shortage and will attend regularly from next week. please consider my case.<br>**162:** Just checking: Sir, I have an attendance shortage and will attend regularly from next week. please consider my case. |
| 208 & 209 | `academic_clarification` | Almost duplicate | **208:** Ma'am, should we attach the source code when submitting the assignment, or is the report alone required?<br>**209:** Quick question: Ma'am, should we attach the source code when submitting the assignment, or is the report alone required? |

### Revisions applied

To retain one representative from each cluster, rows **112, 132, 152, 160, and 208** remain unchanged. The nine other examples were revised using the recommendations above. For each revised row, `normalized_text` now matches the revised English input; `reason`, `key_information`, and `reference_message` were also updated to match. Intent labels and review statuses were not changed.

| Revised row | Intent | Revised input and normalized text | Updated reason; key information | Updated reference message |
| --- | --- | --- | --- | --- |
| 113 | `attendance_request` | Sir, the bus broke down on Monday, and I couldn't get to class. Is there any way to have my attendance for that session reviewed? | Reports missing Monday's class after a bus breakdown and asks whether attendance can be reviewed; missed Monday's class, bus breakdown, asks whether attendance can be reviewed. | Dear Sir, I could not attend Monday's class because the bus broke down. Could you please review my attendance for that session? |
| 114 | `attendance_request` | I missed Monday's class because my bus broke down, Sir. Could you tell me if attendance consideration is possible? | Reports missing Monday's class because of a bus breakdown and asks about attendance consideration; Monday class missed, bus breakdown, asks whether attendance consideration is possible. | Dear Sir, I missed Monday's class because my bus broke down. Could you please let me know whether attendance consideration is possible? |
| 133 | `attendance_request` | Ma'am, I missed two lectures due to a family emergency. Could you advise me on the process for requesting attendance consideration? | Reports missing two lectures because of a family emergency and asks how to request attendance consideration; missed 2 lectures, family emergency, asks about the attendance consideration process. | Dear Ma'am, I missed two lectures because of a family emergency. Could you please advise me on the process for requesting consideration for my attendance shortage? |
| 134 | `attendance_request` | I had to miss two lectures because of a family emergency, Ma'am. Is there any way to request consideration for the resulting shortage? | Requests consideration for an attendance shortage after missing two lectures due to a family emergency; missed 2 lectures, family emergency, requests consideration for the resulting attendance shortage. | Dear Ma'am, I missed two lectures because of a family emergency. Is there a way to request consideration for my resulting attendance shortage? |
| 153 | `attendance_request` | Sir, traffic delayed me and I missed the first period. Could the attendance for that lecture be reviewed? | Missed the first period because of traffic and asks for the lecture's attendance to be reviewed; missed first period, traffic delay, asks for attendance review. | Dear Sir, traffic delayed me and I missed the first period. Could you please review the attendance for that lecture? |
| 154 | `attendance_request` | I was stuck in traffic and missed the first period, Sir. Would it be possible to request consideration for my attendance? | Missed the first period because of traffic and asks whether attendance consideration is possible; missed first period, traffic, asks whether attendance consideration is possible. | Dear Sir, I missed the first period because I was stuck in traffic. Could I please request consideration for my attendance in that lecture? |
| 161 | `attendance_request` | Sir, my attendance is short. I plan to attend every class from next week onward, and I hope you will consider my situation. | Has an attendance shortage, plans to attend regularly from next week, and asks for consideration; attendance shortage, plans to attend every class from next week onward, asks for consideration. | Dear Sir, I have an attendance shortage and plan to attend every class from next week onward. I hope you will consider my situation. |
| 162 | `attendance_request` | I've fallen short on attendance, Sir, but I'll be regular from next week. Could you please take my circumstances into account? | Reports an attendance shortage, says they will attend regularly from next week, and requests consideration; attendance shortage, plans to attend regularly from next week, requests consideration. | Dear Sir, I have an attendance shortage, but I will attend regularly starting next week. Could you please take my circumstances into account? |
| 209 | `academic_clarification` | Ma'am, for this assignment, should I upload the source code with the report, or is the report by itself enough? | Asks whether the assignment submission should include source code as well as the report; assignment submission, asks whether to include source code with the report or submit only the report. | Dear Ma'am, should I submit the source code along with the report, or is the report alone sufficient? |

## Final checks

- **Dataset size:** 300 records.
- **Intent distribution:** 75 each for `assignment_extension`, `attendance_request`, `academic_clarification`, and `academic_reply`.
- **`python check_dataset.py`:** Passed after the revisions. It reports 300 records, 75 per intent, no duplicates, no missing required values, and **0 consistency/review warnings**.
- **Backup:** `data/dataset_backup_25.csv` was left unchanged (SHA-256: `3072387C99F705DC5A81070508EA7FE213599C4C731C721B1E1DAD918322D4CD`).
- **Validation status:** All records remain synthetic. The seven approved rows carry `human_review_approved`; the other 293 retain their review-required statuses. This does not mark the entire synthetic dataset as human-validated.
- **Follow-up dataset state:** Nine examples were revised to resolve the similarity pairs. The seven approved records' message fields and intent labels remain unchanged. The dataset remains at 300 records and 75 per intent; the backup is unchanged, and no model was trained.
