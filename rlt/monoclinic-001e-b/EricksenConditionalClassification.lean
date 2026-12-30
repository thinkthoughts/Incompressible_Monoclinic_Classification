import Ericksen.IncompressibleClassificationAssembly
import EricksenSmoothBridge

/- RLT-MONOCLINIC-001E-B B05 partial composition candidate.
   Both theorem inputs remain explicit. Appendix J dimension discharge and
   actual Stage 056 integration are separate gates. -/
namespace RLT.Monoclinic
open Ericksen.Local Ericksen.Variable

theorem conditional_smooth_necessity
    (morrey : analyticConstraintInterior)
    (bound : orderedSpectralDimensionBound) :
    ∀ c : Chart, isochoric c → smoothLawBalance c → listed c :=
  necessity_iff_smooth.mp
    (incompressible_necessity_of_interior_and_dimension morrey bound)

theorem conditional_smooth_classification
    (morrey : analyticConstraintInterior)
    (bound : orderedSpectralDimensionBound) (c : Chart) :
    smoothUniversal c ↔ listed c :=
  (smoothUniversal_iff_incompressible c).trans
    (incompressible_iff_listed_of_interior_and_dimension morrey bound c)

end RLT.Monoclinic

#print RLT.Monoclinic.conditional_smooth_necessity
#print RLT.Monoclinic.conditional_smooth_classification
#print axioms RLT.Monoclinic.conditional_smooth_necessity
#print axioms RLT.Monoclinic.conditional_smooth_classification
