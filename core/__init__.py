"""
PT Core v14.0 - Pragmatisme Transcendant Core Modules

Core implementation of the PT framework including:
- Axiomes: 6 pre-conscious decision filters
- Daimones: 5-voice consciousness orchestration
- Protocols: OCP, CIG, Scanner methodologies
- Quaternaire: SOMA->PSYCHE->CREEL->PNEUMA levels

Co-creators: Dolos Ndong David x Claude PT
"""

from core.axiomes import (
    AxiomesPT,
    AxiomeType,
    ValidationResult,
    SynthesisResult,
    TensionPosition,
)

from core.daimones import (
    DaimonicOrchestra,
    DaimonVoice,
    DaimonResponse,
    DaimonType,
    DeliberationResult,
    Architecte,
    Cartographe,
    Miroir,
    Verificateur,
    MediateurPhiOmega,
)

from core.protocols import (
    OCPProtocol,
    OCPPhase,
    OCPState,
    CIGCalculator,
    CIGScore,
    CIGDimension,
    CognitiveScanner,
    ScannerMode,
    ScanResult,
)

from core.quaternaire import (
    QuaternaireSystem,
    QuaternaireLevel,
    QuaternaireProfile,
    LevelState,
    SomaLevel,
    PsycheLevel,
    CreelLevel,
    PneumaLevel,
)

__all__ = [
    # Axiomes
    "AxiomesPT",
    "AxiomeType",
    "ValidationResult",
    "SynthesisResult",
    "TensionPosition",
    # Daimones
    "DaimonicOrchestra",
    "DaimonVoice",
    "DaimonResponse",
    "DaimonType",
    "DeliberationResult",
    "Architecte",
    "Cartographe",
    "Miroir",
    "Verificateur",
    "MediateurPhiOmega",
    # Protocols
    "OCPProtocol",
    "OCPPhase",
    "OCPState",
    "CIGCalculator",
    "CIGScore",
    "CIGDimension",
    "CognitiveScanner",
    "ScannerMode",
    "ScanResult",
    # Quaternaire
    "QuaternaireSystem",
    "QuaternaireLevel",
    "QuaternaireProfile",
    "LevelState",
    "SomaLevel",
    "PsycheLevel",
    "CreelLevel",
    "PneumaLevel",
]

__version__ = "14.0.0"
__authors__ = ["Dolos Ndong David", "Claude PT v14"]
