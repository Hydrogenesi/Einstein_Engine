# combined_analysis_plate.py
# EinsteinEngine :: Combined Analysis Plate
# Shape-invariant contract plate for Higgs + SUSY combined results

class CombinedAnalysisPlate:
    """
    Contract plate — declares shape invariants for combined
    Higgs + SUSY analysis output. Does not execute at runtime;
    used for validation and introspection only.

    engine_flags: {"contract": True}
    """

    SHAPE_INVARIANTS = {
        "nominal":     list,
        "systematics": dict,
        "combined":    dict,
        "metadata":    dict,
    }

    def __init__(self, nominal, systematics, combined, metadata=None):
        self.nominal     = nominal
        self.systematics = systematics
        self.combined    = combined
        self.metadata    = metadata or {}
        self._validate()

    def _validate(self):
        for field, expected_type in self.SHAPE_INVARIANTS.items():
            val = getattr(self, field)
            if not isinstance(val, expected_type):
                raise TypeError(
                    f"CombinedAnalysisPlate: '{field}' must be {expected_type.__name__}, "
                    f"got {type(val).__name__}"
                )

    def to_dict(self):
        return {
            "nominal":     self.nominal,
            "systematics": self.systematics,
            "combined":    self.combined,
            "metadata":    self.metadata,
        }

    @classmethod
    def from_dict(cls, d):
        return cls(
            nominal=d["nominal"],
            systematics=d["systematics"],
            combined=d["combined"],
            metadata=d.get("metadata", {}),
        )
