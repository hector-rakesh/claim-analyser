Need to create a analysis system which has services such as Plan Loader, Scenario Generator, Claims replay engine, Metrics+server. Project already has placeholders created for these functions. below are the sample analysis

Baseline Plan
Current plan:
•	Coinsurance = 12%
•	Deductible = $50
•	Copay = $15
The user can modify any parameter (e.g., increase coinsurance to 20%).


Auto-Generated Scenario:
Scenario	Purpose	Example Changes
A – Cost Reduction	Reduce insurer costs	Coinsurance 20%, Deductible $100, Copay $20
B – Balanced Plan	Balance cost and member affordability	Coinsurance 18%, Deductible $75, Copay $25
C – Higher Utilization	Encourage members to use healthcare services	Coinsurance 8%, Deductible $25, Copay $10
D – High-Deductible Plan	Shift routine costs to members	Deductible $500, Coinsurance 10%, Copay $10
E – Premium Benefits	Provide richer coverage and better member experience	Coinsurance 5%, Deductible $0, Copay $5


Claims Replay Analysis
For each scenario, historical claims data is replayed to calculate:
•	Projected insurer cost
•	Member out-of-pocket cost
•	Utilization impact
•	Risk exposure


Scoring
Each scenario is ranked using:
Score = 0.4 × Utilization − 0.4 × Cost − 0.2 × Risk
The highest-scoring scenario represents the best balance between healthcare utilization, cost efficiency, and risk.
