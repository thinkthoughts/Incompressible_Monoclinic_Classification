import PaperDimension
import EricksenConditionalClassification

/- B05: discharge the ordered spectral dimension input with the actual
   upstream Appendix J theorem. Interior regularity remains explicit.
   This is not an import of Stage 056's actual SmoothIsotropic. -/
namespace RLT.Monoclinic
open Ericksen.Local Ericksen.Variable

theorem ordered_dimension_proved : orderedSpectralDimensionBound := by
  intro d pos lo hi _vol
  exact Ericksen.AppendixJ.Integration.ordered_paper_dimension d pos lo hi

theorem smooth_necessity_of_interior (morrey : analyticConstraintInterior) :
    ∀ c : Chart, isochoric c → smoothLawBalance c → listed c :=
  conditional_smooth_necessity morrey ordered_dimension_proved

theorem smooth_classification_of_interior
    (morrey : analyticConstraintInterior) (c : Chart) :
    smoothUniversal c ↔ listed c :=
  conditional_smooth_classification morrey ordered_dimension_proved c

end RLT.Monoclinic

#print RLT.Monoclinic.ordered_dimension_proved
#print RLT.Monoclinic.smooth_necessity_of_interior
#print RLT.Monoclinic.smooth_classification_of_interior
#print axioms RLT.Monoclinic.ordered_dimension_proved
#print axioms RLT.Monoclinic.smooth_necessity_of_interior
#print axioms RLT.Monoclinic.smooth_classification_of_interior
