# Data Validation and Cleaning Report

## 1. Dataset Overview

| Attribute | Details |
|---|---|
| Dataset | Deutsche Bahn Passenger Rail |
| Analysis Period | 1 December 2025 – 31 December 2025 |
| Total Records | 19,670,928 |
| Number of Columns | 29 |
| Data Format | Parquet |
| Extraction Status | Final records only |

The dataset contains December 2025 passenger rail observations for services classified as Deutsche Bahn passenger rail. The original raw data was preserved separately from the processed dataset.

---

## 2. Validation Checks

### 2.1 Duplicate Record Validation

**Objective:** Identify repeated train events in the processed dataset.

The following combination was used as the event key:

- `trip_id`
- `stop_sequence`
- `is_arrival`

**Results:**

| Metric | Result |
|---|---:|
| Total Records | 19,670,928 |
| Unique Event Keys | 19,670,928 |
| Potential Duplicate Event Keys | 0 |

**Conclusion:** No repeated event keys were detected using the selected combination of columns.

This check does not rule out duplicates under other possible definitions of an event.

### 2.2 Missing Value Validation

**Objective:** Check the completeness of important timestamp and delay columns.

| Column | Missing Records |
|---|---:|
| `time_schedule` | 0 |
| `time_real` | 0 |
| `delay` | 0 |

The four Boolean columns examined also contained no NULL values:

- `is_arrival`
- `is_cancelled`
- `is_final`
- `is_regional`

**Conclusion:** No missing values were detected in the examined columns.

### 2.3 Timestamp and Delay Consistency

**Objective:** Verify whether the recorded delay values match the difference between actual and scheduled timestamps.

The following calculation was used:

$$
\text{Calculated Delay} =
\text{time\_real} - \text{time\_schedule}
$$

**Results:**

| Metric | Result |
|---|---:|
| Total Records | 19,670,928 |
| Inconsistent Delay Records | 0 |
| Maximum Difference | 0 seconds |

**Conclusion:** All recorded delay values matched the calculated difference between scheduled and real timestamps.

This confirms arithmetic consistency but does not independently establish the real-world accuracy of the recorded timestamps.

### 2.4 Boolean Column Validation

**Objective:** Examine the value distributions and completeness of the Boolean columns.

The following columns were examined:

- `is_arrival`
- `is_cancelled`
- `is_final`
- `is_regional`

**Results:**

| Column | TRUE | FALSE |
|---|---:|---:|
| `is_arrival` | 9,835,316 | 9,835,612 |
| `is_cancelled` | 673,572 | 18,997,356 |
| `is_final` | 19,670,928 | 0 |
| `is_regional` | 19,665,415 | 5,513 |

No NULL values or unexpected Boolean categories were detected.

All records had `is_final = TRUE`, consistent with the extraction filter applied during dataset preparation.

**Conclusion:** The examined Boolean columns passed the value and completeness checks.

### 2.5 Arrival and Departure Event Structure

**Objective:** Examine the distribution of arrival and departure records and identify repeated or missing event combinations at individual journey stops.

**Arrival and Departure Distribution:**

| Event Type | Total Records | Unique Journeys |
|---|---:|---:|
| Arrivals | 9,835,316 | 665,526 |
| Departures | 9,835,612 | 665,537 |

**Journey-Stop Event Combinations:**

| Event Combination | Count |
|---|---:|
| Departure Only | 665,177 |
| Arrival Only | 664,881 |
| One Arrival and One Departure | 9,170,435 |
| Multiple Arrival/Departure Events | 0 |
| **Total Journey-Stop Combinations** | **10,500,493** |

Departure-only records can occur at the beginning of a journey, while arrival-only records can occur at the end.

These patterns are not automatically considered data-quality issues.

**Conclusion:** No repeated arrival or departure events were detected for the same journey-stop combination using the selected grouping.

### 2.6 Chronological Consistency Validation

**Objective:** Identify potential chronological inconsistencies in recorded train movements.

Two checks were performed.

**A. Arrival and Departure Order at the Same Stop**

The expected relationship is:

$$
\text{Arrival Time} \leq \text{Departure Time}
$$

| Metric | Result |
|---|---:|
| Stops with Both Non-Cancelled Events | 8,847,243 |
| Departure-Before-Arrival Cases | 50,797 |
| Maximum Recorded Dwell Time | 30,300 seconds (8h 25m) |

**B. Chronological Order Between Consecutive Stops**

The expected relationship is:

$$
\text{Previous Departure Time}
\leq
\text{Next Arrival Time}
$$

| Metric | Result |
|---|---:|
| Consecutive-Stop Comparisons | 9,491,775 |
| Backwards Timestamp Events | 13,754 |

**Conclusion:** Some chronological inconsistencies were identified. These observations may result from unusual operational situations or data-quality issues. Their causes have not yet been established.

They were therefore flagged rather than automatically removed.

The chronological checks used non-cancelled events and selected event timestamps. Their results should be interpreted as screening indicators rather than confirmed invalid records.

### 2.7 Extreme Delay Investigation

**Objective:** Examine unusually large delay observations and determine whether they should automatically be excluded.

Several representative train journeys and stop-level observations were investigated.

The investigation identified extreme delay records, including observations with delays exceeding several hours.

However, an unusually large delay does not necessarily indicate an invalid observation. It may represent a genuine operational disruption or a timestamp anomaly.

**Cleaning Decisions:**

- Extreme delays were not automatically removed.
- Potentially suspicious observations were reviewed.
- Records were retained because their invalidity could not be established conclusively.

---

## 3. Data Cleaning Decisions

Based on the validation results, the following decisions were established:

| Validation Area | Decision |
|---|---|
| Duplicate Event Keys | No removal required |
| Missing Scheduled Timestamps | No removal required |
| Missing Real Timestamps | No removal required |
| Missing Delay Values | No removal required |
| Delay Calculation Inconsistencies | No removal required |
| Boolean Values | No correction required |
| Repeated Arrival/Departure Events | No removal required |
| Chronological Inconsistencies | Flagged; retained |
| Extreme Delay Observations | Retained pending evidence of invalidity |

The original raw dataset remains unchanged. Cleaning decisions are documented separately to preserve data traceability and reproducibility.

---

## 4. Validation Summary

The following validation checks were completed:

1. Duplicate event validation.
2. Missing value validation.
3. Timestamp and delay consistency validation.
4. Boolean column validation.
5. Arrival and departure event structure validation.
6. Chronological consistency validation.
7. Extreme delay investigation.

The dataset passed the duplicate-key, timestamp completeness, delay completeness, delay arithmetic, and Boolean-value checks.

Some chronological inconsistencies and extreme delay observations were identified and retained for transparency.

---

## 5. Stage 4 Conclusion

The December 2025 Deutsche Bahn passenger rail dataset underwent systematic validation to assess its completeness, consistency and structural reliability.

No duplicate event keys, missing values in the examined columns, or arithmetic inconsistencies between timestamps and delay values were detected.

Some chronological inconsistencies and unusually large delays were identified. These observations were not automatically removed because their invalidity could not be established conclusively.

The validation findings and limitations have been documented to support transparent and reproducible analysis.

**Stage 4 – Data Validation and Cleaning: Completed.**

---

## 6. Next Project Stage

The next stage is **Exploratory Data Analysis (EDA)**.

The analysis will expand to examine:

- Punctuality by train category.
- Punctuality by time of day.
- Weekday versus weekend performance.
- Station-level punctuality.
- Delay distributions.
- Cancellation patterns.

These analyses will help identify the major factors and patterns associated with Deutsche Bahn passenger rail punctuality.
