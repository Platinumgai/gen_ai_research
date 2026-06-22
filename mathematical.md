# Mathematical Formulation of RADS Framework

## 1. Cost Score

The Cost Score evaluates the economic feasibility of a deployment.

### Total Cost of Ownership (TCO)

TCO = Hardware Cost + Infrastructure Cost + Energy Cost + Maintenance Cost + Human Verification Cost

Where:

* Hardware Cost = GPU / FPGA purchase cost
* Infrastructure Cost = Cloud subscription or hosting cost
* Energy Cost = Electricity consumption cost
* Maintenance Cost = Operational and support expenses
* Human Verification Cost = Cost of manual review and validation

### Cost Score

Cost Score = 100 × (Minimum TCO / Current TCO)

Range: 0 – 100

Higher score indicates lower deployment cost.

---

## 2. Trust Score

Trust Score measures reliability and risk associated with AI outputs.

### Risk Mapping

Hallucination Risk:

* Low = 100
* Medium = 70
* High = 40

Verification Requirement:

* Low = 100
* Medium = 70
* High = 40

Compliance Requirement:

* Low = 100
* Medium = 70
* High = 40

Privacy Requirement:

* Low = 100
* Medium = 70
* High = 40

### Trust Score

Trust Score =
(Hallucination Score +
Verification Score +
Compliance Score +
Privacy Score) / 4

Range: 0 – 100

Higher score indicates greater trustworthiness.

---

## 3. Sustainability Score

Sustainability Score evaluates environmental impact.

### Monthly Energy Consumption

Energy (kWh) =
(Power (W) × 24 × 30) / 1000

### Monthly Carbon Emissions

Carbon (kg CO₂) =
Energy × Carbon Factor

### Monthly Water Usage

Water (L) =
Energy × Water Factor

### Sustainability Score

Sustainability Score =
(Energy Score +
Carbon Score +
Water Score) / 3

Range: 0 – 100

Higher score indicates lower environmental impact.

---

## 4. Performance Score

Performance Score evaluates AI capability and deployment performance.

### Components

* Model Quality Score
* Throughput Score
* Latency Score

### Formula

Performance Score =
(Quality Score +
Throughput Score +
Latency Score) / 3

Range: 0 – 100

Higher score indicates better performance.

---

## 5. RADS Score

The final recommendation score.

### Weighted Formula

RADS =
0.30 × Cost Score
+
0.30 × Trust Score
+
0.20 × Sustainability Score
+
0.20 × Performance Score

Range: 0 – 100

Higher score indicates a more suitable deployment option.

---

## 6. Recommendation Rule

For each deployment type:

* Cloud RADS
* GPU RADS
* FPGA RADS

The deployment with the highest RADS score is selected.

### Decision Function

Recommended Deployment

=

argmax

(Cloud RADS,
GPU RADS,
FPGA RADS)

---

## Example

Cloud:

* Cost = 70
* Trust = 90
* Sustainability = 60
* Performance = 95

Cloud RADS

= 0.30(70)

* 0.30(90)
* 0.20(60)
* 0.20(95)

= 79

GPU:

= 81

FPGA:

= 88

Result:

Recommended Deployment = FPGA
