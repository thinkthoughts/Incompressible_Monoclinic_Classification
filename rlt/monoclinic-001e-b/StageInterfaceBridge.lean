import MCJoin.SmoothIsotropicInterface
import EricksenDimensionBridge

/- B04 relocated-interface check. Actual source block relocated by the
   runner; no duplicate or independently restated SmoothIsotropic. -/
namespace RLT.Monoclinic

theorem necessity_iff_stage_smooth :
    Ericksen.Local.necessity ↔ Mono.Join.Classification.SmoothIsotropic := by
  exact necessity_iff_smooth

theorem stage_smooth_of_interior
    (morrey : Ericksen.Variable.analyticConstraintInterior) :
    Mono.Join.Classification.SmoothIsotropic := by
  exact smooth_necessity_of_interior morrey

end RLT.Monoclinic

#print Mono.Join.Classification.SmoothIsotropic
#print RLT.Monoclinic.necessity_iff_stage_smooth
#print RLT.Monoclinic.stage_smooth_of_interior
#print axioms RLT.Monoclinic.necessity_iff_stage_smooth
#print axioms RLT.Monoclinic.stage_smooth_of_interior
