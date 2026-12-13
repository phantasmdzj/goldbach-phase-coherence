import Mathlib.Tactic
/- Algebraic consequences only. The analytic inequalities are explicit hypotheses. -/
namespace PhaseWindow

theorem sparse {u x z : ℝ}
    (hu : u ≤ 0.058) (hz : z^2 ≤ 0.01025*u)
    (hx : x ≤ 0.587502*u + z) : x < 0.05857 := by
  by_contra! h
  have hh : 0.02448 ≤ z := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hh) (show 0 ≤ z + 0.02448 by linarith)]

theorem phase {u x z c : ℝ}
    (hu : u ≤ 0.07) (hz : z^2 ≤ 0.01025*u)
    (hx : x ≤ 0.587502*c + z) (hf : 0.05857 ≤ x) :
    0.77*u < c := by
  by_contra! h
  have hh : 0.02690 ≤ z := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hh) (show 0 ≤ z + 0.02690 by linarith)]

theorem pairs {d w z : ℝ} (hd : d ≤ 0.01633) (hw : 0.77 - d ≤ w)
    (hz : w^2 - d ≤ z) : 0.55 < z := by
  have a : 0.75367 ≤ w := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr a) (show 0 ≤ w + 0.75367 by linarith)]

#print axioms sparse
#print axioms phase
#print axioms pairs
end PhaseWindow
