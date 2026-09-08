# systematics_operator.py
# EinsteinEngine :: Systematics Operator
# Applies systematic variations to Higgs/SUSY arrays

class SystematicsOperator:
    """
    Applies a set of named systematic variations to input arrays.
    Each variation produces an up/down shifted copy of the nominal.
    """

    DEFAULT_SYSTEMATICS = [
        "JES",   # Jet energy scale
        "JER",   # Jet energy resolution
        "BTAG",  # B-tagging efficiency
        "MET",   # Missing transverse energy
        "PDF",   # Parton distribution functions
    ]

    def __init__(self, systematics=None):
        self.systematics = systematics if systematics is not None else self.DEFAULT_SYSTEMATICS

    def apply(self, arr, variation, direction="up"):
        """
        Apply a single systematic variation to an array.
        Returns a shifted copy (stub: +/-2% shift).
        """
        factor = 1.02 if direction == "up" else 0.98
        return [x * factor for x in arr]

    def run_all(self, arr):
        """
        Run all systematics in both directions.
        Returns dict of {variation: {"up": [...], "down": [...]}}
        """
        results = {}
        for syst in self.systematics:
            results[syst] = {
                "up":   self.apply(arr, syst, "up"),
                "down": self.apply(arr, syst, "down"),
            }
        return results

    def summary(self, arr):
        """
        Returns nominal + all systematics in one block.
        """
        return {
            "nominal":     list(arr),
            "systematics": self.run_all(arr),
        }
