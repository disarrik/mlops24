#!/bin/bash
BASE="http://localhost:8000"

curl -s "$BASE/health" | jq .
curl -s -X POST "$BASE/api/v1/predict" -H "Content-Type: application/json" \
  -d '{"age":0.04,"sex":-0.05,"bmi":0.06,"bp":-0.04,"s1":-0.03,"s2":0.02,"s3":-0.01,"s4":0.01,"s5":0.02,"s6":-0.04}' | jq .
curl -s -X POST "$BASE/api/v1/predict" -H "Content-Type: application/json" \
  -d '{"age":0.02,"sex":0.05,"bmi":0.08,"bp":0.01,"s1":0.00,"s2":0.03,"s3":-0.02,"s4":0.02,"s5":0.05,"s6":0.01}' | jq .
curl -s -X POST "$BASE/api/v1/predict" -H "Content-Type: application/json" \
  -d '{"age":-0.01,"sex":-0.04,"bmi":0.02,"bp":0.03,"s1":-0.01,"s2":0.01,"s3":0.02,"s4":-0.01,"s5":0.00,"s6":0.03}' | jq .
