"""Fixed exact constants only. Dom the Developer.
No modulus, integration, primality test, factor search, or target input.
The written calculus proof is a separate obligation.
"""
from fractions import Fraction as F
from pathlib import Path
import json, sys
if len(sys.argv) != 1:
    raise SystemExit("This fixed checker accepts no arguments.")
a = F(307, 40)
checks = {
    "minimum_B": 20*15*6 == 1800,
    "r_sqrtB_ratio": 20*6 > 100,
    "N_B_ratio": F(1, 20*6) == F(1, 120),
    "coarse_c": F(17, 8)**2 > F(9, 2),
    "original_quadratic_coefficient": 400*F(22, 7)**2 < 9*a**3,
    "original_fifth_moment_coefficient": 544**2*F(22, 7) < 5*a**6,
    "original_local_sum": F(3,80)+F(1,80) == F(1,20),
    "original_total_sum": F(1,300)+F(251,4000) == F(793,12000),
    "original_sum_margin": F(1,15)-F(793,12000) == F(7,12000),
    "original_distance_coefficient": 2*F(9,8)/(15*20) == F(3,400),
    "original_2048_bound": F(3,400*2050) == F(3,820000),
    "original_2048_decimal": F(3,820000) < F(3659,10**9),
    "ratio_of_upper_bounds": F(277,200000)/F(3,820000) == F(11357,30),
    "a_above_fifteen_halves": a > F(15,2),
    "a_above_seven": a > 7,
    "Jacobian_tail_prefactor": 3*a > 16,
    "Jacobian_tail_exponent": a/16 > F(1,3),
    "exponential_series_coefficient": F(162,120) == F(27,20),
    "Gaussian_tail_constant": F(27,20*1800) == F(3,4000) < F(1,1000),
    "outer_mass_exponent": -22-F(21,2)*4 == -64,
    "outer_mass_constant": F(1,2**64) < F(1,1000),
    "Jacobian_quadratic_coefficient": F(1,4)/a < F(1,30),
    "Jacobian_cubic_coefficient": 680**2 < 5*3**5*a**3,
    "Jacobian_local_sum": F(1,30)+F(1,400) == F(43,1200),
    "Jacobian_tail_sum": 2*F(1,8)/1000 == F(1,4000),
    "Jacobian_total_sum": F(43,1200)+F(1,4000) == F(433,12000),
    "Jacobian_sum_margin": F(1,25)-F(433,12000) == F(47,12000),
    "Jacobian_distance_coefficient": 2*F(9,8)/25 == F(9,100),
    "bit2048_B_coefficient": 20*2050 == 41000,
    "Jacobian_scaled_2048_bound": F(9,100)/41000 == F(9,4100000),
}
for name, passed in checks.items():
    if passed is not True:
        raise ArithmeticError(name)
result = {
    "status": "PASS", "author": "Dom the Developer",
    "scope": "Fixed rational constants supplementing written accuracy proofs.",
    "arithmetic": "Python integers and Fraction; no floating-point arithmetic.",
    "checks": checks, "exact_check_count": len(checks),
    "unchanged_estimator_2048_Q_error_bound": "3/820000",
    "Jacobian_estimator_Q_error_bound": "9/(100*B)",
    "Jacobian_estimator_2048_Q_error_bound": "9/(4100000*N)",
    "ratio_of_upper_bounds": "11357/30",
    "ratio_scope": "Ratio of proved upper bounds, not measured error or runtime.",
    "moduli_constructed_or_tested": 0, "integral_evaluations": 0,
    "factor_search_performed": False, "evaluator_implemented": False,
    "formal_verification": False, "deterministic_record": True,
    "cost_scope": "Fixed small-constant checks; no scaling benchmark."
}
Path(__file__).with_name("global_constants_results.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({"status":"PASS","exact_check_count":len(checks),"moduli_tested":0,"integrals":0}))
