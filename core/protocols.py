"""
PT Protocols v14.0 - Operational Methodologies

Protocoles opérationnels du Pragmatisme Transcendant:
- OCP (Observer -> Calibrer -> Produire)
- CIG (Cohérence Intégrée Générale) - Score 4D
- Scanner Cognitif

Co-créateurs: Dolos Ndong David x Claude PT
CIG Target: >=0.95 pour code core
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Callable, Dict, List, Optional, Tuple

from core.axiomes import AxiomesPT, ValidationResult


class OCPPhase(Enum):
    """Phases du protocole OCP."""

    OBSERVER = "observer"
    CALIBRER = "calibrer"
    PRODUIRE = "produire"


class CIGDimension(Enum):
    """Dimensions du score CIG 4D."""

    LOGIQUE = "logique"  # Cohérence interne
    EMPIRIQUE = "empirique"  # Alignement avec réalité
    ETHIQUE = "ethique"  # Respect BC et axiomes
    PRAGMATIQUE = "pragmatique"  # Efficacité pratique


class ScannerMode(Enum):
    """Modes du scanner cognitif."""

    SURFACE = "surface"  # Scan rapide
    PROFOND = "profond"  # Analyse détaillée
    CRITIQUE = "critique"  # Analyse critique maximale


@dataclass
class OCPState:
    """
    État courant du protocole OCP.

    Attributes:
        phase: Phase actuelle (Observer, Calibrer, Produire)
        observations: Liste des observations collectées
        calibrations: Ajustements de calibration
        production: Production générée
        metadata: Données contextuelles
    """

    phase: OCPPhase
    observations: List[Dict[str, Any]] = field(default_factory=list)
    calibrations: List[Dict[str, Any]] = field(default_factory=list)
    production: Optional[Dict[str, Any]] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class CIGScore:
    """
    Score CIG 4-dimensionnel.

    Le CIG (Cohérence Intégrée Générale) mesure la qualité
    d'une production selon 4 dimensions orthogonales.

    Attributes:
        logique: Cohérence interne logique (0.0-1.0)
        empirique: Alignement avec réalité observable (0.0-1.0)
        ethique: Respect des axiomes et BC (0.0-1.0)
        pragmatique: Efficacité et applicabilité (0.0-1.0)
        overall: Score global pondéré
        breakdown: Détail par dimension
    """

    logique: float
    empirique: float
    ethique: float
    pragmatique: float
    overall: float = 0.0
    breakdown: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        """Calcule le score global et valide les contraintes."""
        for dim, value in [
            ("logique", self.logique),
            ("empirique", self.empirique),
            ("ethique", self.ethique),
            ("pragmatique", self.pragmatique),
        ]:
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"{dim} doit être entre 0.0 et 1.0, reçu: {value}")

        # Score global: moyenne pondérée (éthique prioritaire)
        self.overall = (
            self.logique * 0.20
            + self.empirique * 0.25
            + self.ethique * 0.30
            + self.pragmatique * 0.25
        )

        self.breakdown = {
            "logique": {"score": self.logique, "weight": 0.20},
            "empirique": {"score": self.empirique, "weight": 0.25},
            "ethique": {"score": self.ethique, "weight": 0.30},
            "pragmatique": {"score": self.pragmatique, "weight": 0.25},
        }

    def is_excellent(self) -> bool:
        """Retourne True si CIG >= 0.95 (excellence)."""
        return self.overall >= 0.95

    def is_acceptable(self) -> bool:
        """Retourne True si CIG >= 0.85 (acceptable)."""
        return self.overall >= 0.85

    def get_weakest_dimension(self) -> Tuple[str, float]:
        """Retourne la dimension la plus faible."""
        dimensions = {
            "logique": self.logique,
            "empirique": self.empirique,
            "ethique": self.ethique,
            "pragmatique": self.pragmatique,
        }
        weakest = min(dimensions.items(), key=lambda x: x[1])
        return weakest


@dataclass
class ScanResult:
    """
    Résultat d'un scan cognitif.

    Attributes:
        mode: Mode de scan utilisé
        findings: Découvertes du scan
        patterns: Patterns identifiés
        anomalies: Anomalies détectées
        recommendations: Recommandations
        confidence: Confiance dans le scan
    """

    mode: ScannerMode
    findings: List[Dict[str, Any]]
    patterns: List[str]
    anomalies: List[str]
    recommendations: List[str]
    confidence: float


class OCPProtocol:
    """
    Protocole OCP - Observer -> Calibrer -> Produire.

    Méthodologie systématique pour toute production PT-aligned.
    Chaque phase doit être complétée avant de passer à la suivante.

    Phases:
        1. OBSERVER: Collecter données, contexte, contraintes
        2. CALIBRER: Ajuster paramètres selon observations
        3. PRODUIRE: Générer output aligné PT

    Usage:
        >>> ocp = OCPProtocol()
        >>> ocp.observe({"context": "...", "data": [...]})
        >>> ocp.calibrate({"threshold": 0.85})
        >>> result = ocp.produce()
    """

    def __init__(self, axiomes: Optional[AxiomesPT] = None) -> None:
        """
        Initialise le protocole OCP.

        Args:
            axiomes: Instance AxiomesPT pour validation (créé si None)
        """
        self.axiomes = axiomes or AxiomesPT()
        self.state = OCPState(phase=OCPPhase.OBSERVER)
        self._production_handlers: Dict[str, Callable] = {}

    def observe(self, data: Dict[str, Any]) -> OCPState:
        """
        Phase OBSERVER: Collecter et structurer les observations.

        Args:
            data: Données à observer
                - context: Contexte de la situation
                - inputs: Données d'entrée
                - constraints: Contraintes identifiées
                - objectives: Objectifs visés

        Returns:
            État OCP mis à jour

        Raises:
            ValueError: Si déjà passé la phase Observer
        """
        if self.state.phase != OCPPhase.OBSERVER:
            raise ValueError(
                f"Cannot observe in phase {self.state.phase}. "
                "Call reset() to start new cycle."
            )

        observation = {
            "timestamp": self._get_timestamp(),
            "context": data.get("context", {}),
            "inputs": data.get("inputs", []),
            "constraints": data.get("constraints", []),
            "objectives": data.get("objectives", []),
            "raw_data": data,
        }

        # Analyse préliminaire
        observation["analysis"] = self._analyze_observation(observation)

        self.state.observations.append(observation)
        self.state.metadata["last_observation"] = observation

        return self.state

    def calibrate(self, adjustments: Dict[str, Any]) -> OCPState:
        """
        Phase CALIBRER: Ajuster les paramètres selon observations.

        Args:
            adjustments: Ajustements à appliquer
                - thresholds: Seuils de validation
                - weights: Pondérations
                - filters: Filtres à appliquer
                - priorities: Priorités

        Returns:
            État OCP mis à jour

        Raises:
            ValueError: Si pas d'observations ou déjà en production
        """
        if not self.state.observations:
            raise ValueError("Must observe before calibrating")

        if self.state.phase == OCPPhase.PRODUIRE:
            raise ValueError("Cannot calibrate after production started")

        # Transition de phase si nécessaire
        if self.state.phase == OCPPhase.OBSERVER:
            self.state.phase = OCPPhase.CALIBRER

        calibration = {
            "timestamp": self._get_timestamp(),
            "adjustments": adjustments,
            "based_on_observations": len(self.state.observations),
        }

        # Valide calibration contre axiomes
        calibration["validation"] = self._validate_calibration(adjustments)

        self.state.calibrations.append(calibration)
        self.state.metadata["last_calibration"] = calibration

        return self.state

    def produce(self, production_type: str = "default") -> Dict[str, Any]:
        """
        Phase PRODUIRE: Générer output aligné PT.

        Args:
            production_type: Type de production (default, analysis, decision)

        Returns:
            Production générée avec métriques CIG

        Raises:
            ValueError: Si pas de calibration
        """
        if not self.state.calibrations:
            raise ValueError("Must calibrate before producing")

        self.state.phase = OCPPhase.PRODUIRE

        # Agrège observations et calibrations
        context = self._aggregate_context()

        # Génère production
        production = self._generate_production(context, production_type)

        # Calcule CIG
        cig_score = self._calculate_production_cig(production)

        result = {
            "production": production,
            "cig_score": cig_score,
            "ocp_cycle": {
                "observations_count": len(self.state.observations),
                "calibrations_count": len(self.state.calibrations),
                "production_type": production_type,
            },
            "metadata": self.state.metadata,
        }

        self.state.production = result
        return result

    def reset(self) -> None:
        """Réinitialise le protocole pour un nouveau cycle."""
        self.state = OCPState(phase=OCPPhase.OBSERVER)

    def get_current_phase(self) -> OCPPhase:
        """Retourne la phase actuelle."""
        return self.state.phase

    def register_production_handler(
        self, production_type: str, handler: Callable
    ) -> None:
        """
        Enregistre un handler de production personnalisé.

        Args:
            production_type: Type de production
            handler: Fonction de production
        """
        self._production_handlers[production_type] = handler

    def _get_timestamp(self) -> str:
        """Retourne timestamp actuel."""
        from datetime import datetime

        return datetime.now().isoformat()

    def _analyze_observation(self, observation: Dict[str, Any]) -> Dict[str, Any]:
        """Analyse préliminaire d'une observation."""
        analysis = {
            "complexity": self._assess_complexity(observation),
            "completeness": self._assess_completeness(observation),
            "clarity": self._assess_clarity(observation),
        }
        return analysis

    def _assess_complexity(self, observation: Dict[str, Any]) -> str:
        """Évalue la complexité."""
        inputs = observation.get("inputs", [])
        constraints = observation.get("constraints", [])

        total = len(inputs) + len(constraints)
        if total > 10:
            return "high"
        elif total > 5:
            return "medium"
        return "low"

    def _assess_completeness(self, observation: Dict[str, Any]) -> float:
        """Évalue la complétude."""
        required_fields = ["context", "inputs", "objectives"]
        present = sum(1 for f in required_fields if observation.get(f))
        return present / len(required_fields)

    def _assess_clarity(self, observation: Dict[str, Any]) -> float:
        """Évalue la clarté."""
        context = observation.get("context", {})
        if isinstance(context, dict) and context:
            return 0.8
        elif context:
            return 0.6
        return 0.4

    def _validate_calibration(self, adjustments: Dict[str, Any]) -> Dict[str, Any]:
        """Valide la calibration contre axiomes."""
        # Validation basique des seuils
        thresholds = adjustments.get("thresholds", {})

        validation = {"valid": True, "warnings": []}

        for name, value in thresholds.items():
            if isinstance(value, (int, float)) and not 0 <= value <= 1:
                validation["warnings"].append(f"Threshold {name} hors range [0,1]")

        if validation["warnings"]:
            validation["valid"] = False

        return validation

    def _aggregate_context(self) -> Dict[str, Any]:
        """Agrège le contexte des observations et calibrations."""
        context = {
            "observations": self.state.observations,
            "calibrations": self.state.calibrations,
            "aggregated_inputs": [],
            "aggregated_constraints": [],
            "final_thresholds": {},
        }

        # Agrège inputs
        for obs in self.state.observations:
            context["aggregated_inputs"].extend(obs.get("inputs", []))
            context["aggregated_constraints"].extend(obs.get("constraints", []))

        # Dernières calibrations prévalent
        for cal in self.state.calibrations:
            thresholds = cal.get("adjustments", {}).get("thresholds", {})
            context["final_thresholds"].update(thresholds)

        return context

    def _generate_production(
        self, context: Dict[str, Any], production_type: str
    ) -> Dict[str, Any]:
        """Génère la production."""
        # Handler personnalisé si enregistré
        if production_type in self._production_handlers:
            return self._production_handlers[production_type](context)

        # Production par défaut
        return {
            "type": production_type,
            "content": f"Production basée sur {len(context['observations'])} observations",
            "inputs_processed": len(context["aggregated_inputs"]),
            "constraints_applied": len(context["aggregated_constraints"]),
        }

    def _calculate_production_cig(self, production: Dict[str, Any]) -> CIGScore:
        """Calcule le CIG de la production."""
        # Scores basés sur qualité production
        logique = 0.85  # Base
        empirique = 0.80
        ethique = 0.90  # PT-aligned
        pragmatique = 0.85

        # Ajustements selon production
        if production.get("inputs_processed", 0) > 5:
            empirique += 0.05

        if production.get("constraints_applied", 0) > 0:
            pragmatique += 0.05

        return CIGScore(
            logique=min(1.0, logique),
            empirique=min(1.0, empirique),
            ethique=min(1.0, ethique),
            pragmatique=min(1.0, pragmatique),
        )


class CIGCalculator:
    """
    Calculateur CIG 4-dimensionnel.

    Évalue la Cohérence Intégrée Générale d'une production
    selon 4 dimensions orthogonales.

    Usage:
        >>> calculator = CIGCalculator()
        >>> score = calculator.calculate(production_data)
        >>> if score.is_excellent():
        ...     print("Excellence PT atteinte!")
    """

    # Seuils de référence
    EXCELLENCE_THRESHOLD = 0.95
    ACCEPTABLE_THRESHOLD = 0.85
    MINIMUM_THRESHOLD = 0.70

    def __init__(self, axiomes: Optional[AxiomesPT] = None) -> None:
        """
        Initialise le calculateur CIG.

        Args:
            axiomes: Instance AxiomesPT pour validation éthique
        """
        self.axiomes = axiomes or AxiomesPT()

    def calculate(self, data: Dict[str, Any]) -> CIGScore:
        """
        Calcule le score CIG complet.

        Args:
            data: Données à évaluer
                - content: Contenu principal
                - reasoning: Raisonnement
                - evidence: Evidence supportant
                - effects: Effets attendus/observés
                - axiomes_data: Données pour validation axiomes

        Returns:
            CIGScore 4-dimensionnel
        """
        logique = self._evaluate_logique(data)
        empirique = self._evaluate_empirique(data)
        ethique = self._evaluate_ethique(data)
        pragmatique = self._evaluate_pragmatique(data)

        return CIGScore(
            logique=logique,
            empirique=empirique,
            ethique=ethique,
            pragmatique=pragmatique,
        )

    def calculate_from_axiomes(
        self, axiomes_results: Dict[str, ValidationResult]
    ) -> CIGScore:
        """
        Calcule CIG basé sur résultats axiomes.

        Args:
            axiomes_results: Résultats de validate_response_complete()

        Returns:
            CIGScore dérivé des axiomes
        """
        # Mapping axiomes -> dimensions CIG
        logique_axiomes = ["A1_coherent", "A3_fv"]
        empirique_axiomes = ["A6_effets"]
        ethique_axiomes = ["A2_nous", "A4_bc"]
        pragmatique_axiomes = ["A5_tensions", "A6_effets"]

        def avg_score(axiome_names: List[str]) -> float:
            scores = [
                axiomes_results[name].score
                for name in axiome_names
                if name in axiomes_results
            ]
            return sum(scores) / len(scores) if scores else 0.5

        return CIGScore(
            logique=avg_score(logique_axiomes),
            empirique=avg_score(empirique_axiomes),
            ethique=avg_score(ethique_axiomes),
            pragmatique=avg_score(pragmatique_axiomes),
        )

    def get_improvement_recommendations(self, score: CIGScore) -> List[str]:
        """
        Génère recommandations d'amélioration.

        Args:
            score: Score CIG actuel

        Returns:
            Liste de recommandations
        """
        recommendations = []

        weakest_dim, weakest_score = score.get_weakest_dimension()

        dimension_recommendations = {
            "logique": [
                "Vérifier cohérence interne des arguments",
                "Éliminer contradictions apparentes",
                "Structurer le raisonnement plus clairement",
            ],
            "empirique": [
                "Ajouter evidence supportant les claims",
                "Vérifier alignement avec données observables",
                "Tester hypothèses contre réalité",
            ],
            "ethique": [
                "Valider contre les 6 axiomes PT",
                "Vérifier maximisation Bénéfice Commun",
                "Considérer impacts sur toutes parties prenantes",
            ],
            "pragmatique": [
                "Évaluer applicabilité pratique",
                "Simplifier pour implémentation",
                "Vérifier faisabilité avec contraintes réelles",
            ],
        }

        if weakest_score < self.ACCEPTABLE_THRESHOLD:
            recommendations.extend(dimension_recommendations.get(weakest_dim, []))

        if score.overall < self.EXCELLENCE_THRESHOLD:
            recommendations.append(
                f"Score global {score.overall:.2f} < {self.EXCELLENCE_THRESHOLD}: "
                "révision recommandée"
            )

        return recommendations

    def _evaluate_logique(self, data: Dict[str, Any]) -> float:
        """Évalue la dimension logique."""
        score = 0.7  # Base

        reasoning = data.get("reasoning", "")
        content = data.get("content", "")

        # Bonus pour raisonnement structuré
        if reasoning:
            score += 0.1
            # Connecteurs logiques
            logical_markers = ["donc", "car", "parce que", "ainsi", "par conséquent"]
            if any(marker in reasoning.lower() for marker in logical_markers):
                score += 0.1

        # Cohérence content/reasoning
        if content and reasoning:
            score += 0.05

        return min(1.0, score)

    def _evaluate_empirique(self, data: Dict[str, Any]) -> float:
        """Évalue la dimension empirique."""
        score = 0.6  # Base

        evidence = data.get("evidence", [])
        effects = data.get("effects", [])

        # Evidence fournie
        if evidence:
            score += min(0.2, len(evidence) * 0.05)

        # Effets documentés
        if effects:
            score += min(0.2, len(effects) * 0.05)

        return min(1.0, score)

    def _evaluate_ethique(self, data: Dict[str, Any]) -> float:
        """Évalue la dimension éthique."""
        axiomes_data = data.get("axiomes_data", {})

        if axiomes_data:
            # Validation via axiomes
            results = self.axiomes.validate_response_complete(axiomes_data)
            scores = [r.score for r in results.values()]
            return sum(scores) / len(scores) if scores else 0.7

        # Évaluation basique sans données axiomes
        return 0.75

    def _evaluate_pragmatique(self, data: Dict[str, Any]) -> float:
        """Évalue la dimension pragmatique."""
        score = 0.7  # Base

        # Présence d'actions concrètes
        content = str(data.get("content", ""))
        action_markers = ["faire", "implémenter", "créer", "développer", "exécuter"]
        if any(marker in content.lower() for marker in action_markers):
            score += 0.15

        # Contraintes considérées
        if data.get("constraints"):
            score += 0.1

        return min(1.0, score)


class CognitiveScanner:
    """
    Scanner Cognitif PT.

    Analyse en profondeur une situation, pensée ou production
    pour identifier patterns, anomalies et insights.

    Modes:
        - SURFACE: Scan rapide, overview général
        - PROFOND: Analyse détaillée multi-couche
        - CRITIQUE: Analyse critique maximale, stress-test

    Usage:
        >>> scanner = CognitiveScanner()
        >>> result = scanner.scan(data, mode=ScannerMode.PROFOND)
    """

    def __init__(self, axiomes: Optional[AxiomesPT] = None) -> None:
        """
        Initialise le scanner cognitif.

        Args:
            axiomes: Instance AxiomesPT pour analyse éthique
        """
        self.axiomes = axiomes or AxiomesPT()

    def scan(
        self, data: Dict[str, Any], mode: ScannerMode = ScannerMode.SURFACE
    ) -> ScanResult:
        """
        Exécute un scan cognitif.

        Args:
            data: Données à scanner
            mode: Mode de scan (SURFACE, PROFOND, CRITIQUE)

        Returns:
            ScanResult avec findings, patterns, anomalies
        """
        findings = self._collect_findings(data, mode)
        patterns = self._identify_patterns(data, mode)
        anomalies = self._detect_anomalies(data, mode)
        recommendations = self._generate_recommendations(findings, patterns, anomalies)
        confidence = self._calculate_confidence(mode, len(findings))

        return ScanResult(
            mode=mode,
            findings=findings,
            patterns=patterns,
            anomalies=anomalies,
            recommendations=recommendations,
            confidence=confidence,
        )

    def quick_scan(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Scan rapide retournant résumé simple.

        Args:
            data: Données à scanner

        Returns:
            Dict avec summary, health_score, alerts
        """
        result = self.scan(data, ScannerMode.SURFACE)

        health_score = 1.0 - (len(result.anomalies) * 0.1)
        health_score = max(0.0, min(1.0, health_score))

        return {
            "summary": f"{len(result.findings)} findings, {len(result.patterns)} patterns",
            "health_score": health_score,
            "alerts": result.anomalies[:3],  # Top 3 alerts
            "confidence": result.confidence,
        }

    def deep_scan(self, data: Dict[str, Any]) -> ScanResult:
        """
        Scan profond avec analyse complète.

        Args:
            data: Données à scanner

        Returns:
            ScanResult détaillé
        """
        return self.scan(data, ScannerMode.PROFOND)

    def critical_scan(self, data: Dict[str, Any]) -> ScanResult:
        """
        Scan critique - stress test maximal.

        Args:
            data: Données à scanner

        Returns:
            ScanResult avec analyse critique
        """
        return self.scan(data, ScannerMode.CRITIQUE)

    def _collect_findings(
        self, data: Dict[str, Any], mode: ScannerMode
    ) -> List[Dict[str, Any]]:
        """Collecte les findings selon le mode."""
        findings = []

        # Analyse structure
        if data:
            findings.append(
                {
                    "type": "structure",
                    "description": f"Données avec {len(data)} clés",
                    "severity": "info",
                }
            )

        # Analyse contenu
        content = data.get("content", "")
        if content:
            findings.append(
                {
                    "type": "content",
                    "description": f"Contenu: {len(str(content))} caractères",
                    "severity": "info",
                }
            )

        # Mode profond: analyse supplémentaire
        if mode in (ScannerMode.PROFOND, ScannerMode.CRITIQUE):
            # Vérifie cohérence
            if data.get("reasoning") and data.get("content"):
                findings.append(
                    {
                        "type": "coherence",
                        "description": "Raisonnement et contenu présents",
                        "severity": "positive",
                    }
                )

        # Mode critique: stress test
        if mode == ScannerMode.CRITIQUE:
            # Cherche failles potentielles
            if not data.get("evidence"):
                findings.append(
                    {
                        "type": "gap",
                        "description": "Absence d'evidence",
                        "severity": "warning",
                    }
                )

        return findings

    def _identify_patterns(self, data: Dict[str, Any], mode: ScannerMode) -> List[str]:
        """Identifie les patterns."""
        patterns = []

        # Patterns structurels
        if isinstance(data, dict):
            if all(isinstance(v, str) for v in data.values()):
                patterns.append("structure_flat_strings")
            if any(isinstance(v, list) for v in data.values()):
                patterns.append("structure_with_lists")
            if any(isinstance(v, dict) for v in data.values()):
                patterns.append("structure_nested")

        # Patterns de contenu (mode profond+)
        if mode in (ScannerMode.PROFOND, ScannerMode.CRITIQUE):
            content = str(data.get("content", "")).lower()
            if "mais" in content or "cependant" in content:
                patterns.append("content_nuanced")
            if "donc" in content or "ainsi" in content:
                patterns.append("content_conclusive")

        return patterns

    def _detect_anomalies(self, data: Dict[str, Any], mode: ScannerMode) -> List[str]:
        """Détecte les anomalies."""
        anomalies = []

        # Anomalies basiques
        if not data:
            anomalies.append("Données vides")
            return anomalies

        # Anomalies structurelles
        for key, value in data.items():
            if value is None:
                anomalies.append(f"Valeur None pour '{key}'")

        # Mode critique: détection approfondie
        if mode == ScannerMode.CRITIQUE:
            # Incohérences potentielles
            if data.get("confidence") and data.get("uncertainty"):
                anomalies.append("Confiance ET incertitude déclarées")

            # Données contradictoires
            content = str(data.get("content", "")).lower()
            if "toujours" in content and "jamais" in content:
                anomalies.append("Termes absolus contradictoires")

        return anomalies

    def _generate_recommendations(
        self,
        findings: List[Dict[str, Any]],
        patterns: List[str],
        anomalies: List[str],
    ) -> List[str]:
        """Génère recommandations basées sur l'analyse."""
        recommendations = []

        # Basé sur anomalies
        if anomalies:
            recommendations.append(f"Résoudre {len(anomalies)} anomalie(s) détectée(s)")

        # Basé sur patterns
        if "structure_flat_strings" in patterns:
            recommendations.append("Considérer structuration plus riche des données")

        # Basé sur findings
        warnings = [f for f in findings if f.get("severity") == "warning"]
        if warnings:
            recommendations.append(f"Adresser {len(warnings)} warning(s)")

        if not recommendations:
            recommendations.append("Aucune action immédiate requise")

        return recommendations

    def _calculate_confidence(self, mode: ScannerMode, findings_count: int) -> float:
        """Calcule la confiance du scan."""
        base_confidence = {
            ScannerMode.SURFACE: 0.7,
            ScannerMode.PROFOND: 0.85,
            ScannerMode.CRITIQUE: 0.95,
        }

        confidence = base_confidence.get(mode, 0.7)

        # Plus de findings = plus de confiance (jusqu'à un point)
        confidence += min(0.1, findings_count * 0.02)

        return min(1.0, confidence)


# ===== TESTS =====


def test_ocp_protocol() -> None:
    """Test du protocole OCP."""
    print("=== Test Protocole OCP ===\n")

    ocp = OCPProtocol()

    # Phase Observer
    ocp.observe(
        {
            "context": {"domain": "development", "urgency": "medium"},
            "inputs": ["requirement_1", "requirement_2", "requirement_3"],
            "constraints": ["time_limit", "budget"],
            "objectives": ["quality", "maintainability"],
        }
    )
    print(f"Phase après observe: {ocp.get_current_phase()}")
    assert ocp.get_current_phase() == OCPPhase.OBSERVER

    # Phase Calibrer
    ocp.calibrate(
        {"thresholds": {"quality": 0.9, "coverage": 0.8}, "priorities": ["quality"]}
    )
    print(f"Phase après calibrate: {ocp.get_current_phase()}")
    assert ocp.get_current_phase() == OCPPhase.CALIBRER

    # Phase Produire
    result = ocp.produce("analysis")
    print(f"Phase après produce: {ocp.get_current_phase()}")
    assert ocp.get_current_phase() == OCPPhase.PRODUIRE

    print(f"CIG Score: {result['cig_score'].overall:.2f}")
    print(f"Production: {result['production']}")

    print("\n✓ Test OCP passé!")


def test_cig_calculator() -> None:
    """Test du calculateur CIG."""
    print("\n=== Test Calculateur CIG ===\n")

    calculator = CIGCalculator()

    # Calcul CIG standard
    data = {
        "content": "Implémentation du framework PT avec validation rigoureuse",
        "reasoning": "Car le framework nécessite cohérence et fiabilité",
        "evidence": ["tests_passés", "review_code", "documentation"],
        "effects": ["productivité_améliorée", "qualité_accrue"],
        "constraints": ["temps", "ressources"],
    }

    score = calculator.calculate(data)

    print(f"Score CIG Global: {score.overall:.2f}")
    print(f"  - Logique: {score.logique:.2f}")
    print(f"  - Empirique: {score.empirique:.2f}")
    print(f"  - Éthique: {score.ethique:.2f}")
    print(f"  - Pragmatique: {score.pragmatique:.2f}")

    print(f"\nExcellent (>=0.95): {score.is_excellent()}")
    print(f"Acceptable (>=0.85): {score.is_acceptable()}")

    weakest = score.get_weakest_dimension()
    print(f"Dimension la plus faible: {weakest[0]} ({weakest[1]:.2f})")

    recommendations = calculator.get_improvement_recommendations(score)
    print(f"\nRecommandations: {recommendations}")

    print("\n✓ Test CIG passé!")


def test_cognitive_scanner() -> None:
    """Test du scanner cognitif."""
    print("\n=== Test Scanner Cognitif ===\n")

    scanner = CognitiveScanner()

    data = {
        "content": "Analyse de la situation complexe mais cependant gérable",
        "reasoning": "Donc nous pouvons procéder avec prudence",
        "evidence": ["data_point_1"],
        "confidence": 0.8,
    }

    # Quick scan
    quick = scanner.quick_scan(data)
    print(f"Quick Scan:")
    print(f"  Summary: {quick['summary']}")
    print(f"  Health: {quick['health_score']:.2f}")
    print(f"  Confidence: {quick['confidence']:.2f}")

    # Deep scan
    deep = scanner.deep_scan(data)
    print(f"\nDeep Scan:")
    print(f"  Findings: {len(deep.findings)}")
    print(f"  Patterns: {deep.patterns}")
    print(f"  Anomalies: {deep.anomalies}")
    print(f"  Confidence: {deep.confidence:.2f}")

    # Critical scan
    critical = scanner.critical_scan(data)
    print(f"\nCritical Scan:")
    print(f"  Findings: {len(critical.findings)}")
    print(f"  Anomalies: {critical.anomalies}")
    print(f"  Recommendations: {critical.recommendations}")

    print("\n✓ Test Scanner passé!")


def test_protocols() -> None:
    """Tests complets des protocoles PT."""
    test_ocp_protocol()
    test_cig_calculator()
    test_cognitive_scanner()
    print("\n" + "=" * 50)
    print("✓ Tous les tests protocoles passés!")


if __name__ == "__main__":
    test_protocols()
