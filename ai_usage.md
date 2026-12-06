# AI usage

**Tool:** Claude Code (Anthropic, model Claude Opus 5.5) running in the VS Code extension on Windows.
It read the files, ran Python, searched the web and wrote the code and answers. I directed it,
interrupted it when it went in a direction I did not want, and checked the results.

This is a summary. The full conversation is attached separately as the prompt history.

---

## 1. My prompts (verbatim, in order)

I am working on a Python data engineering problem involving company record reconciliation.

I have two CSV files, register_a.csv and register_b.csv, each containing around 50,000 company records.

The goal is to identify records referring to the same company, even when company names, addresses, city names and incorporation dates are written differently.

Before writing any code, help me understand the problem and propose a practical architecture.

Consider:
- Text normalization
- Company name variations and abbreviations
- Missing values
- Address and city normalization
- Incorporation date normalization
- Candidate generation and blocking
- Fuzzy matching
- Confidence scoring
- Duplicate handling

Constraints:
- No internet access during execution
- One CPU core
- Execution time below 90 seconds
- Data will be unseen

Explain the trade-offs between accuracy, precision, recall and execution time. Do not immediately generate the complete implementation. I want to make the architectural decisions first.

Prompt:2

I want to inspect the two input CSV files before implementing the matching algorithm.

Help me write a Python data profiling script that examines:
1. Column names and data types
2. Missing values in each column
3. Unique company names
4. Common abbreviations and naming patterns
5. Different incorporation date formats
6. Duplicate records
7. Differences in city, address and jurisdiction formats

Generate useful summary statistics and sample records.

Do not modify the original CSV files. I want to understand the actual data characteristics before deciding on the normalization strategy. 

Prompt:3

Based on the dataset profiling, I want to implement a company name normalization module.

Help me design a reusable Python function that handles:
- Uppercase and lowercase differences
- Punctuation and whitespace
- LTD, LIMITED, PRIVATE, PVT and other legal suffixes
- Common company abbreviations
- Special characters
- Unicode normalization

Explain which transformations are safe and which could accidentally merge two different companies.

Keep the original company name available for later inspection. Provide unit tests with realistic examples, including edge cases.

Prompt:4

I want to review the normalization rules before using them in the matching pipeline.

Now I want to design the candidate generation stage.

Comparing every record in register_a.csv with every record in register_b.csv would be computationally expensive.

Suggest an efficient blocking strategy using available fields such as:
- Normalized company name
- Jurisdiction
- City
- Address
- Incorporation year

Explain how multiple blocking keys can improve recall without creating too many candidate pairs.

Consider missing fields and shortened city names. Estimate the computational complexity and explain how to avoid missing genuine matches.

Do not assume that one blocking key will work for every record.

I have a candidate generation strategy. Now help me design a record matching and scoring module.

I want to combine multiple signals:
- Company name similarity
- Address similarity
- City similarity
- Jurisdiction agreement
- Incorporation date agreement

Prompt:5
Explain suitable string similarity methods and how to combine their results into a match score.

I need to distinguish between:
- Strong matches
- Possible matches
- Non-matches

Pay special attention to false positives. A similar company name alone should not automatically establish a match.

Suggest a configurable scoring system that I can validate against sample_key.csv rather than choosing arbitrary thresholds.

I have implemented an initial version of the matching pipeline.

The assignment provides sample_key.csv containing 2,500 records from file A and their correct matches.

Help me build an evaluation script to measure:
- Precision
- Recall
- F1 score

Prompt:6
Explain how to correctly compare my predicted pairs against the sample ground truth.

I want to experiment with different thresholds and matching strategies.

Also explain the limitations of evaluating on only a sample of the dataset. Do not assume that the sample represents every type of company record equally.

My current matching implementation needs performance improvements.

The assignment requires:
- Approximately 50,000 records per file
- Under 90 seconds
- One CPU core
- No internet access

Help me profile the implementation and identify bottlenecks.

Consider:
- Repeated string normalization
- Inefficient nested loops
- Candidate pair explosion
- DataFrame operations
- Caching normalized values
- Efficient data structures
- Unnecessary computations

Suggest optimizations without sacrificing matching quality.

I want to benchmark each change independently and compare execution time and F1 score before and after optimization.

Review my completed company reconciliation project against the internship requirements.

Check:
1. Whether matches.csv has exactly two columns and no header.
2. Whether record IDs are correctly mapped.
3. Whether duplicate pairs are handled.
4. Whether missing values cause errors.
5. Whether the implementation works offline.
6. Whether run.sh accepts the required three arguments.
7. Whether the project can run on a clean Linux environment.
8. Whether claims.json contains realistic expected precision, recall and F1 values.

Help me create edge-case tests and a reproducible benchmarking script.

Do not invent performance measurements or evaluation results. Identify anything that I still need to test myself.
