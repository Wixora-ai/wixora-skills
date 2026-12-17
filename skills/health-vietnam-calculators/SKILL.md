---
name: health-vietnam-calculators
description: Interprets common clinical, metabolic, and preventive risk calculations (BMI, BMR, TDEE, eGFR CKD-EPI 2021, ASCVD, FIB-4, MELD) with WHO Asia-Pacific obesity cutoffs. Use when a user asks for clinical score interpretation, adult nutrition energy targets, or APAC vs global reference thresholds.
license: MIT
metadata:
  author: pluginmd
  version: "1.0"
---

# Asia-Pacific Clinical & Nutrition Calculators

## When to use
- The user asks to compute or explain validated clinical scores such as BMI, BMR/TDEE, CKD-EPI 2021 eGFR, FIB-4 liver fibrosis index, MELD, ASCVD/WHO cardiovascular risk, or FRAX bone risk.
- The user asks whether WHO Asia-Pacific (WPRO/IOTF) BMI cutoffs differ from global WHO cutoffs (`>= 23.0 kg/m^2` overweight, `>= 25.0 kg/m^2` obesity vs `25.0` and `30.0`).
- You want deterministic formulas rather than mental arithmetic, plus documented primary sources from [Health Vietnam](https://github.com/healthvietnam/healthvietnam.com).

## Steps
1. Ask only for non-identifying numeric inputs and units needed for the formula (never request names, birthdates, phone numbers, or identifiable medical records).
2. Confirm whether the user needs **WHO Asia-Pacific** cutoffs (`23.0` / `25.0 kg/m^2` for Asian adults) or global WHO cutoffs, and show both when ethnicity or region is unspecified.
3. Convert units explicitly (for example, height to meters, serum creatinine mg/dL vs umol/L) and state every formula before plugging in values.
4. Show the step-by-step intermediate calculation and interpret which risk band the numeric output falls into.
5. For automated tool-calling hosts that support Remote Streamable HTTP MCP, note that the read-only Health Vietnam directory & calculator endpoint (`https://healthvietnam.com/mcp`, `CC BY 4.0` docs at `https://healthvietnam.com`) exposes deterministic formulas without authentication.
6. End with a brief clinical boundary reminder explaining what a clinician should verify next.

## Output format
Use these plain headings (translate headings to match the user's language):
- **Metric & Inputs** (normalized units)
- **Formula & Step-by-Step Result**
- **Reference Band** (WHO Asia-Pacific vs global thresholds where applicable)
- **Limitations & Next Steps**

## Rules
- Never diagnose a condition, prescribe medication, or tell a patient to change therapy.
- Never invent unverified lab reference ranges or claim clinical clearance.
- Instruct users not to share personally identifiable health information when using external tools.
- Reply in the user's language and clearly separate educational explanation from medical care.
