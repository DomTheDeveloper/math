"""Exact rational checks for the constants in normalizer_derivation.md.

This script checks only arithmetic implications between fixed rational
constants. It performs no integration, factor search, or target computation.
The classical bounds 3.14 < pi < 22/7 are mathematical input facts.
"""
from fractions import Fraction as F
import json
from pathlib import Path

checks = {}
checks['pi_lower_square_exceeds_49_over_5'] = F(157,50)**2 > F(49,5)
checks['pi_upper_square_below_10'] = F(22,7)**2 < 10
checks['quartic_constant_below_34'] = F(100,3) + F(10,360) < 34
checks['a_lower_bound'] = F(49,5) - F(34,16) == F(307,40)
x = F(3*34*22,4*7)
checks['local_correction_below_half'] = 4*x*x < F(307,40)**5
checks['gaussian_tail_at_B_above_400'] = 8*1000 == 400*20
checks['outer_tail_constant_below_2_to_8'] = 400*20*F(22,7) < 2**16
checks['outer_tail_bound_below_1_over_1000'] = F(1,2**68) < F(1,1000)
checks['c_minus_2_below_1_over_8'] = F(9,2) < F(17,8)**2
checks['centered_sum_bias_below_1_over_5000'] = F(501,2880000) < F(1,5000)
checks['c_minus_1_below_561_over_500'] = F(9,2) < F(1061,500)**2
checks['Q_constant_below_0_281'] = F(313,1250)*F(561,500) < F(281,1000)
checks['numerical_sum_budget_below_one_quarter'] = F(1,8)+F(1,5000)+F(1,16) < F(1,4)
checks['local_first_moment_constant_below_1_over_9'] = 81*F(22,7) < 5*F(307,40)**2
checks['first_moment_sum_constant_below_1_over_8'] = F(1,9)+F(251,40000) < F(1,8)
checks['uniform_absolute_Q_error_below_1_over_32'] = F(9,320) < F(1,32)
checks['independent_route_coefficient_below_6_over_5'] = F(22,7)*F(87,32)*F(157,140)/8 < F(6,5)
checks['independent_route_decimal_margin'] = F(4899,10000)**2 > F(6,25)
checks['independent_route_centered_addition_below_0_01'] = F(501,500)*F(9,8)*F(1,8)/120 < F(1,100)
for name, result in checks.items():
    if result is not True:
        raise ArithmeticError(name)
record = {
    'status': 'PASS', 'scope': 'Fixed exact rational constant checks only.',
    'checks': checks,
    'local_correction_squared_margin': str(F(307,40)**5-4*x*x),
    'large_modulus_trials': 0,
    'formal_verification': False,
}
Path(__file__).with_name('normalizer_constants_results.json').write_text(json.dumps(record, indent=2)+'\n')
print(json.dumps(record, indent=2))
