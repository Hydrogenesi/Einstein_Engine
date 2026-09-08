# higgs_susy_pipeline.py
# EinsteinEngine :: Higgs SUSY Pipeline
# Top-level pipeline: runs CombinedAnalysisCycle + systematics registry

from combined_cycle import CombinedAnalysisCycle


class HiggsSUSYPipeline:
    """
    Registry-registered pipeline for combined Higgs + SUSY analysis.
    Wired through EinsteinRunner via the OperatorRegistry.

    Dependencies: CombinedAnalysisCycle, SystematicsOperator
    engine_flags: {"runtime": True}
    """

    def __init__(self, systematics_registry=None):
        self.cycle = CombinedAnalysisCycle(systematics_registry)

    def run(self, higgs_arr, susy_arr):
        """
        Execute the full Higgs + SUSY pipeline.

        Args:
            higgs_arr: list of float — Higgs event counts per bin
            susy_arr:  list of float — SUSY event counts per bin

        Returns:
            dict with keys:
                nominal     — combined nominal counts
                systematics — per-variation up/down shifts
                combined    — merged Higgs+SUSY systematics
                metadata    — cycle metadata
        """
        plate = self.cycle.run(higgs_arr, susy_arr)
        return plate.to_dict()
