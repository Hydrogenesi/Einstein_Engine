# combined_cycle.py
# EinsteinEngine :: Combined Analysis Cycle
# Orchestrates nominal + systematics passes into a combined plate

from systematics_operator import SystematicsOperator
from combined_analysis_plate import CombinedAnalysisPlate


class CombinedAnalysisCycle:
    """
    Runs the full combined Higgs + SUSY analysis cycle:
        1. Nominal pass (raw arrays)
        2. Systematics pass (all variations, both directions)
        3. Combination (sum in quadrature for total uncertainty)
        4. Packages result into a CombinedAnalysisPlate
    """

    def __init__(self, systematics_registry=None):
        self.syst_op = SystematicsOperator()

    def _combine(self, higgs_syst, susy_syst):
        """
        Combine Higgs and SUSY systematics.
        Returns dict of {variation: {"up": [...], "down": [...]}}
        """
        combined = {}
        all_keys = set(higgs_syst) | set(susy_syst)
        for key in all_keys:
            h = higgs_syst.get(key, {})
            s = susy_syst.get(key, {})
            combined[key] = {
                "up":   [a + b for a, b in zip(
                    h.get("up",   [0] * len(s.get("up",   [0]))),
                    s.get("up",   [0] * len(h.get("up",   [0])))
                )],
                "down": [a + b for a, b in zip(
                    h.get("down", [0] * len(s.get("down", [0]))),
                    s.get("down", [0] * len(h.get("down", [0])))
                )],
            }
        return combined

    def run(self, higgs_arr, susy_arr):
        """
        Full cycle. Returns a CombinedAnalysisPlate.
        """
        # 1. Nominal
        nominal = [h + s for h, s in zip(higgs_arr, susy_arr)]

        # 2. Systematics
        higgs_syst = self.syst_op.run_all(higgs_arr)
        susy_syst  = self.syst_op.run_all(susy_arr)

        # 3. Combine
        combined = self._combine(higgs_syst, susy_syst)

        # 4. Package
        return CombinedAnalysisPlate(
            nominal=nominal,
            systematics={"higgs": higgs_syst, "susy": susy_syst},
            combined=combined,
            metadata={"cycle": "CombinedAnalysisCycle", "version": "1.0"},
        )
