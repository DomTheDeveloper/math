#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
lake build
lake env lean -DwarningAsError=true FactorRecovery.lean
lake env lean -DwarningAsError=true Implementation.lean
lake env lean -DwarningAsError=true EvaluationLimits.lean
lake env lean -DwarningAsError=true Audit.lean
lake env lean -DwarningAsError=true ImplementationAudit.lean
lake env lean -DwarningAsError=true EvaluationLimitsAudit.lean
