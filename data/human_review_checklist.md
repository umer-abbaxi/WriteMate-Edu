# Human Review Checklist

**Scope:** CSV rows 3, 4, 5, 8, 9, 11, and 13  
**Purpose:** Review the flagged synthetic examples before any edits or model training.  
**Approval status:** Human review approved all seven records under the clarified intent definitions in `data/dataset_review_report.md`. Their current dataset status is `human_review_approved`. No message fields, intent labels, records, or backup content were changed by this approval.

The record snapshots and conditional recommendations below reflect the pre-approval review. They are retained for audit history and are superseded by the approved definitions and decision.

The message-field snapshots below are reproduced from `data/dataset.csv`. Each record remains `source_type: synthetic`. The `review_status` shown inside each snapshot is its pre-approval value; all seven current dataset statuses are `human_review_approved`.

## CSV row 3

### Complete record

- **input_text:** `maam meri tabiyat theek nahi thi is liye assignment complete nahi kar saka`
- **normalized_text:** `Ma'am, meri tabiyat theek nahi thi, is liye assignment complete nahi kar saka.`
- **intent:** `assignment_extension`
- **reason:** `Illness`
- **key_information:** `Assignment incomplete; reason: illness`
- **reference_message:** `Dear Ma'am, I could not complete the assignment because I was unwell.`
- **source_type:** `synthetic`
- **review_status:** `assistant_checked_needs_human_review`

### Findings and recommendation

- **Normalization:** Preserves the meaning. The Roman Urdu says the student was unwell and therefore could not complete the assignment.
- **Intent:** Ambiguous. The message explains incomplete work but does not explicitly ask for an extension.
- **Reference:** Faithfully communicates the stated reason and incomplete assignment; it does not invent an extension request.
- **Ambiguity:** Whether an extension was intended is not stated.
- **Recommendation:** Keep the fields as-is unless the source author confirms an extension request was intended. If confirmed, a possible input is: “Ma'am, I could not complete the assignment because I was unwell. Could I please have an extension to submit it?”

## CSV row 4

### Complete record

- **input_text:** `sir portal par assignment upload nahi ho rahi deadline aaj hai`
- **normalized_text:** `Sir, portal par assignment upload nahi ho rahi. Deadline aaj hai.`
- **intent:** `assignment_extension`
- **reason:** `Technical issue`
- **key_information:** `Assignment upload problem; deadline: today`
- **reference_message:** `Dear Sir, I am having trouble uploading my assignment to the portal, and the deadline is today.`
- **source_type:** `synthetic`
- **review_status:** `assistant_checked_needs_human_review`

### Findings and recommendation

- **Normalization:** Preserves the meaning; spelling, punctuation, and capitalization are regularized without adding a cause.
- **Intent:** Ambiguous. The student reports an upload problem and today's deadline, but does not explicitly ask for extra time.
- **Reference:** Faithfully conveys the upload difficulty and deadline. It does not add a request that was absent from the input.
- **Ambiguity:** The message may be an implicit request for help or an extension, but neither is specified.
- **Recommendation:** Confirm the intended request with the source author. Only if an extension was intended, consider adding an explicit request for advice or additional submission time.

## CSV row 5

### Complete record

- **input_text:** `sir ghar mein emergency ki wajah se assignment kal submit karunga`
- **normalized_text:** `Sir, ghar mein emergency ki wajah se assignment kal submit karunga.`
- **intent:** `assignment_extension`
- **reason:** `Family emergency`
- **key_information:** `Assignment submission planned for tomorrow`
- **reference_message:** `Dear Sir, due to a family emergency, I will submit the assignment tomorrow.`
- **source_type:** `synthetic`
- **review_status:** `assistant_checked_needs_human_review`

### Findings and recommendation

- **Normalization:** Preserves the meaning. In context, `kal` means tomorrow because `karunga` expresses a future action.
- **Intent:** Plausible but not explicit. The student says they will submit tomorrow but does not ask permission or request an extension.
- **Reference:** Faithfully communicates the family emergency and planned submission date.
- **Ambiguity:** No original deadline or request for approval is given.
- **Recommendation:** Retain as-is unless the source author confirms a request was intended. If confirmed, an explicit version could ask whether submitting tomorrow is permitted.

## CSV row 8

### Complete record

- **input_text:** `maam bijli nahi thi is wajah se assignment submit nahi kar paya`
- **normalized_text:** `Ma'am, bijli nahi thi, is wajah se assignment submit nahi kar paya.`
- **intent:** `assignment_extension`
- **reason:** `Power outage`
- **key_information:** `Assignment not submitted; reason: power outage`
- **reference_message:** `Dear Ma'am, I could not submit the assignment because of a power outage.`
- **source_type:** `synthetic`
- **review_status:** `assistant_checked_needs_human_review`

### Findings and recommendation

- **Normalization:** Preserves the meaning; the message states that there was no electricity and the assignment was not submitted.
- **Intent:** Ambiguous. The input reports a non-submission and its cause but does not explicitly ask for extra time.
- **Reference:** Faithfully translates the stated information without adding an extension request.
- **Ambiguity:** Whether the student is asking to submit late is unstated.
- **Recommendation:** Keep the current wording unless the source author confirms a late-submission request was intended. If confirmed, add an explicit request for additional time.

## CSV row 9

### Complete record

- **input_text:** `sir aj meri tabiyat kharab hai is liye class attend nahi kar sakta`
- **normalized_text:** `Sir, aaj meri tabiyat kharab hai, is liye class attend nahi kar sakta.`
- **intent:** `attendance_request`
- **reason:** `Illness`
- **key_information:** `Unable to attend class today`
- **reference_message:** `Dear Sir, I am unwell today and will not be able to attend class.`
- **source_type:** `synthetic`
- **review_status:** `assistant_checked_needs_human_review`

### Findings and recommendation

- **Normalization:** Preserves the meaning; `aj` is normalized to `aaj`, meaning today.
- **Intent:** Attendance-related, but the message is a notification of absence rather than an explicit request for attendance consideration.
- **Reference:** Faithfully communicates the illness and inability to attend. It does not invent a request.
- **Ambiguity:** It is unclear whether the category is intended to include absence notifications as well as requests.
- **Recommendation:** Confirm that `attendance_request` includes absence notifications. If a request was intended, have the source author specify what attendance consideration or assistance is being requested.

## CSV row 11

### Complete record

- **input_text:** `sir kal transport issue ki wajah se university nahi aa saka`
- **normalized_text:** `Sir, kal transport issue ki wajah se university nahi aa saka.`
- **intent:** `attendance_request`
- **reason:** `Transport issue`
- **key_information:** `Absent yesterday; reason: transport issue`
- **reference_message:** `Dear Sir, I could not come to the university yesterday because of a transport issue.`
- **source_type:** `synthetic`
- **review_status:** `assistant_checked_needs_human_review`

### Findings and recommendation

- **Normalization:** Preserves the meaning. Although `kal` can mean yesterday or tomorrow, `nahi aa saka` is past tense here, supporting “yesterday.”
- **Intent:** Attendance-related, but the student only reports a past absence and does not explicitly request consideration.
- **Reference:** Faithfully conveys the absence and transport issue without adding a request.
- **Ambiguity:** Whether attendance consideration is being requested is unstated.
- **Recommendation:** Confirm that absence notifications belong to `attendance_request`. Do not add a request unless the source author approves it.

## CSV row 13

### Complete record

- **input_text:** `sir medical appointment ki wajah se aj class miss hogi`
- **normalized_text:** `Sir, medical appointment ki wajah se aaj class miss hogi.`
- **intent:** `attendance_request`
- **reason:** `Medical appointment`
- **key_information:** `Will miss today's class; reason: medical appointment`
- **reference_message:** `Dear Sir, I will miss today's class because I have a medical appointment.`
- **source_type:** `synthetic`
- **review_status:** `assistant_checked_needs_human_review`

### Findings and recommendation

- **Normalization:** Preserves the meaning; `aj` is normalized to `aaj`, meaning today.
- **Intent:** Attendance-related, but the input notifies the instructor of an upcoming absence without explicitly asking for consideration.
- **Reference:** Faithfully communicates the expected absence and medical appointment. The first-person subject is inferred from context, as is common in this phrasing.
- **Ambiguity:** It is unclear whether this category includes absence notifications or whether a request was intended.
- **Recommendation:** Confirm the intended scope of `attendance_request`. If a request was intended, the source author should specify what consideration is being sought.

## Overall disposition

- **Normalization:** No meaning-changing Roman Urdu normalization issue was identified in these seven records.
- **Intent:** All seven records were approved under the clarified definitions in `data/dataset_review_report.md`; the original intent labels remain unchanged.
- **Reference messages:** All seven preserve their stated content. No request was added where none appeared in the original message.
- **Approval update:** The human decision subsequently approved all seven records under the clarified definitions. Only their `review_status` values were updated; no message fields, intent labels, record count, or backup content were changed. The conditional recommendations above are superseded by the approved decision.
