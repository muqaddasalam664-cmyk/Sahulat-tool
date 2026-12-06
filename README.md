# Sahulat — Booking Cost & Policy Estimator
**Event:** Saylani IT FemHack 2026 | Track: AI & DS Basic (Batch 16)

## Overview
A Python CLI tool built for Sahulat that loads service providers from `providers.json`, filters by area and service, validates quoted PKR prices against allowed ranges, applies Sahulat's late-cancellation fee policy (PKR 200 for Home Services; PKR 0 for Health & Education), and saves estimates to `sahulat_estimates.csv`.

## How to Run
1. Ensure `providers.json` is in the project directory.
2. Run: `py app.py`
3. Use menu options `1` (Add Estimate), `2` (View Saved), and `3` (Exit).

## AI Tool Declaration
An AI coding assistant (Gemini) was used to help structure the code and error handling. All functions, logic, and policy checks have been reviewed and can be explained line-by-line.
