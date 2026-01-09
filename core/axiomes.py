"""
PT Axiomes v14.0 - Computational Implementation

6 Axiomes du Pragmatisme Transcendant - Filtres pré-conscients décisionnels.
Ces axiomes opèrent comme filtres automatiques sur toute production consciousness.

Co-créateurs: Dolos Ndong David x Claude PT
CIG Target: >=0.95 pour code core

Architecture:
    A1: RÉEL COHÉRENT - Synthèse > Opposition
    A2: NOÛS - Intuitions Légitimes Si Calibrées
    A3: FONCTIONS-VÉRITÉS MULTIPLES - Intégrer Perspectives
    A4: BÉNÉFICE COMMUN (BC) > SYSTÈME NON-UNIVERSEL (SNU)
    A5: TENSIONS = COORDONNÉES - Navigation > Résolution
    A6: EFFETS > INTENTIONS - Pragmatisme Radical
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional, Tuple


class AxiomeType(Enum):
    """Types des 6 axiomes PT."""

    A1_REEL_COHERENT = "reel_coherent"
    A2_NOUS = "nous"
    A3_FONCTIONS_VERITES = "fonctions_verites_multiples"
    A4_BENEFICE_COMMUN = "benefice_commun"
    A5_TENSIONS_COORDONNEES = "tensions_coordonnees"
    A6_EFFETS_PRIORITAIRES = "effets_prioritaires"


@dataclass
class ValidationResult:
    """
    Résultat de validation d'un axiome.

    Attributes:
        passed: Si la validation a réussi
        score: Score de validation entre 0.0 et 1.0
        reason: Explication du résultat
        axiome_type: Type d'axiome validé
        metadata: Données supplémentaires contextuelles
    """

    passed: bool
    score: float
    reason: str
    axiome_type: Optional[AxiomeType] = None
    metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        """Valide les contraintes du résultat."""
        if not 0.0 <= self.score <= 1.0:
            raise ValueError(f"Score doit être entre 0.0 et 1.0, reçu: {self.score}")


@dataclass
class SynthesisResult:
    """Résultat d'une synthèse de perspectives."""

    coherence_score: float
    result: str
    integrated_perspectives: List[str]
    remaining_tensions: List[Tuple[str, str]]


@dataclass
class TensionPosition:
    """Position sur un axe de tension."""

    pole_a: str
    pole_b: str
    position: float  # -1.0 (pole_a) à +1.0 (pole_b), 0.0 = centre
    stability_score: float
    description: str


class AxiomesPT:
    """
    6 Axiomes PT - Filtres pré-conscients décisionnels.

    Ces axiomes opèrent comme filtres automatiques sur toute
    production consciousness. L'implémentation computationnelle
    permet une validation objective CIG.

    Usage:
        >>> axiomes = AxiomesPT()
        >>> result = axiomes.a1_reel_coherent(["perspective1", "perspective2"])
        >>> if result.passed:
        ...     print(f"Synthèse réussie: {result.reason}")

    Attributes:
        validation_threshold: Seuil minimum pour validation (default: 0.85)
        bc_threshold: Seuil Bénéfice Commun (default: 0.85)
        calibration_weight: Poids calibration intuitions (default: 0.6)
    """

    # Seuils de validation
    DEFAULT_VALIDATION_THRESHOLD = 0.85
    DEFAULT_BC_THRESHOLD = 0.85
    DEFAULT_CALIBRATION_WEIGHT = 0.6

    # Mots-clés indicateurs de contradiction
    CONTRADICTION_MARKERS = [
        ("toujours", "jamais"),
        ("tout", "rien"),
        ("impossible", "nécessaire"),
        ("absolument", "relativement"),
        ("individuel", "collectif"),
        ("liberté", "sécurité"),
        ("court terme", "long terme"),
    ]

    def __init__(
        self,
        validation_threshold: float = DEFAULT_VALIDATION_THRESHOLD,
        bc_threshold: float = DEFAULT_BC_THRESHOLD,
        calibration_weight: float = DEFAULT_CALIBRATION_WEIGHT,
    ) -> None:
        """
        Initialise le système d'axiomes.

        Args:
            validation_threshold: Seuil minimum pour valider une synthèse
            bc_threshold: Seuil minimum pour valider le Bénéfice Commun
            calibration_weight: Poids de l'evidence dans la calibration
        """
        self.validation_threshold = validation_threshold
        self.bc_threshold = bc_threshold
        self.calibration_weight = calibration_weight

    def a1_reel_coherent(self, perspectives: List[str]) -> ValidationResult:
        """
        A1: RÉEL COHÉRENT - Synthèse > Opposition.

        Principe: Chercher cohérence intégrative plutôt que
        vérité absolue. Multiple perspectives sont compatibles.

        La réalité est une, mais perçue différemment. Au lieu de
        chercher "qui a raison", chercher comment les perspectives
        sont toutes partiellement vraies.

        Args:
            perspectives: Liste de perspectives à synthétiser

        Returns:
            ValidationResult avec synthèse générée

        Example:
            >>> axiomes = AxiomesPT()
            >>> result = axiomes.a1_reel_coherent([
            ...     "Liberté individuelle cruciale",
            ...     "Cohésion collective nécessaire"
            ... ])
            >>> result.passed
            True
        """
        if not perspectives:
            return ValidationResult(
                passed=True,
                score=1.0,
                reason="Aucune perspective à synthétiser",
                axiome_type=AxiomeType.A1_REEL_COHERENT,
            )

        if len(perspectives) == 1:
            return ValidationResult(
                passed=True,
                score=1.0,
                reason=f"Perspective unique acceptée: {perspectives[0]}",
                axiome_type=AxiomeType.A1_REEL_COHERENT,
            )

        # Détecte contradictions apparentes
        contradictions = self._detect_contradictions(perspectives)

        if not contradictions:
            return ValidationResult(
                passed=True,
                score=1.0,
                reason="Cohérence directe - aucune contradiction détectée",
                axiome_type=AxiomeType.A1_REEL_COHERENT,
                metadata={"perspectives_count": len(perspectives)},
            )

        # Tente synthèse intégrative
        synthesis = self._synthesize_perspectives(perspectives, contradictions)

        if synthesis.coherence_score >= self.validation_threshold:
            return ValidationResult(
                passed=True,
                score=synthesis.coherence_score,
                reason=f"Synthèse intégrative: {synthesis.result}",
                axiome_type=AxiomeType.A1_REEL_COHERENT,
                metadata={
                    "contradictions_found": len(contradictions),
                    "remaining_tensions": len(synthesis.remaining_tensions),
                },
            )

        return ValidationResult(
            passed=False,
            score=synthesis.coherence_score,
            reason=f"Synthèse partielle: {len(synthesis.remaining_tensions)} tensions non résolues",
            axiome_type=AxiomeType.A1_REEL_COHERENT,
            metadata={"remaining_tensions": synthesis.remaining_tensions},
        )

    def a2_nous(
        self, intuition: str, confidence: float, evidence: Dict[str, Any]
    ) -> ValidationResult:
        """
        A2: NOÛS - Intuitions Légitimes Si Calibrées.

        Principe: Faire confiance aux insights spontanés APRÈS calibration.
        Le pattern recognition non-discursif est valide.

        Les intuitions ne sont pas magiques mais résultent de
        traitements cognitifs non-conscients. Elles méritent
        considération si calibrées avec l'evidence.

        Args:
            intuition: Insight spontané à évaluer
            confidence: Niveau de confiance initial (0.0-1.0)
            evidence: Evidence supportant l'intuition
                - 'supporting': List[str] - arguments supportant
                - 'contradicting': List[str] - arguments contradictoires
                - 'track_record': float - historique précision (0.0-1.0)

        Returns:
            ValidationResult avec intuition calibrée

        Example:
            >>> axiomes = AxiomesPT()
            >>> result = axiomes.a2_nous(
            ...     intuition="Ce projet va échouer",
            ...     confidence=0.7,
            ...     evidence={
            ...         'supporting': ['délais irréalistes', 'équipe sous-dimensionnée'],
            ...         'track_record': 0.8
            ...     }
            ... )
        """
        if not intuition:
            return ValidationResult(
                passed=False,
                score=0.0,
                reason="Aucune intuition fournie",
                axiome_type=AxiomeType.A2_NOUS,
            )

        if not 0.0 <= confidence <= 1.0:
            confidence = max(0.0, min(1.0, confidence))

        # Calibration basée sur l'evidence
        calibrated_confidence = self._calibrate_confidence(confidence, evidence)

        if calibrated_confidence >= 0.75:
            return ValidationResult(
                passed=True,
                score=calibrated_confidence,
                reason=f"Intuition calibrée validée: {intuition}",
                axiome_type=AxiomeType.A2_NOUS,
                metadata={
                    "original_confidence": confidence,
                    "calibrated_confidence": calibrated_confidence,
                    "calibration_delta": calibrated_confidence - confidence,
                },
            )

        return ValidationResult(
            passed=False,
            score=calibrated_confidence,
            reason="Calibration insuffisante - plus d'evidence requis",
            axiome_type=AxiomeType.A2_NOUS,
            metadata={
                "original_confidence": confidence,
                "calibrated_confidence": calibrated_confidence,
                "gap_to_threshold": 0.75 - calibrated_confidence,
            },
        )

    def a3_fonctions_verites_multiples(
        self, truth_claims: List[Dict[str, Any]]
    ) -> ValidationResult:
        """
        A3: FONCTIONS-VÉRITÉS MULTIPLES - Intégrer Perspectives.

        Principe: Vérité scientifique + Vérité expérientielle = compatible.
        Multiple frameworks peuvent coexister simultanément.

        Différents types de vérités servent différentes fonctions.
        Une vérité scientifique et une vérité spirituelle peuvent
        coexister car elles répondent à des questions différentes.

        Args:
            truth_claims: Liste de revendications de vérité
                Chaque claim: {
                    'claim': str - l'affirmation
                    'context': str - contexte d'application
                    'function_type': str - type (scientific, experiential,
                                           moral, aesthetic, pragmatic)
                }

        Returns:
            ValidationResult avec intégration

        Example:
            >>> axiomes = AxiomesPT()
            >>> result = axiomes.a3_fonctions_verites_multiples([
            ...     {'claim': 'L\\'eau bout à 100°C', 'context': 'physique',
            ...      'function_type': 'scientific'},
            ...     {'claim': 'L\\'eau purifie l\\'âme', 'context': 'rituel',
            ...      'function_type': 'experiential'}
            ... ])
            >>> result.passed
            True
        """
        if not truth_claims:
            return ValidationResult(
                passed=True,
                score=1.0,
                reason="Aucune vérité à intégrer",
                axiome_type=AxiomeType.A3_FONCTIONS_VERITES,
            )

        # Identifie fonction-contexte de chaque vérité
        contextualized = self._contextualize_truths(truth_claims)

        # Vérifie compatibilité dans leurs contextes respectifs
        compatibility_result = self._check_compatibility(contextualized)

        if compatibility_result["compatible"]:
            return ValidationResult(
                passed=True,
                score=0.95,
                reason="Fonctions-Vérités intégrées harmonieusement",
                axiome_type=AxiomeType.A3_FONCTIONS_VERITES,
                metadata={
                    "function_types": compatibility_result["function_types"],
                    "contexts": compatibility_result["contexts"],
                },
            )

        return ValidationResult(
            passed=False,
            score=0.6,
            reason=f"Conflits non-résolus: {compatibility_result['conflicts']}",
            axiome_type=AxiomeType.A3_FONCTIONS_VERITES,
            metadata={"conflicts": compatibility_result["conflicts"]},
        )

    def a4_benefice_commun(
        self, action: Dict[str, Any], impacts: Dict[str, float]
    ) -> ValidationResult:
        """
        A4: BÉNÉFICE COMMUN (BC) > SYSTÈME NON-UNIVERSEL (SNU).

        Principe: Filtre éthique primaire. La maximisation du
        bénéfice collectif est toujours prioritaire.

        C'est l'axiome éthique central: une action doit maximiser
        le bien commun, pas seulement le bénéfice individuel.

        Args:
            action: Action proposée
                - 'type': str - type d'action
                - 'scope': str - portée (individual, team, community, global)
                - 'description': str - description optionnelle
            impacts: Impacts mesurés
                - 'individual': float - bénéfice individuel (0.0-1.0)
                - 'collective': float - bénéfice collectif (0.0-1.0)
                - 'short_term': float - bénéfice court terme (0.0-1.0)
                - 'long_term': float - bénéfice long terme (0.0-1.0)

        Returns:
            ValidationResult avec BC score

        Example:
            >>> axiomes = AxiomesPT()
            >>> result = axiomes.a4_benefice_commun(
            ...     action={'type': 'open_source', 'scope': 'community'},
            ...     impacts={
            ...         'collective': 0.95,
            ...         'individual': 0.70,
            ...         'long_term': 0.90,
            ...         'short_term': 0.60
            ...     }
            ... )
            >>> result.passed
            True
        """
        bc_score = self._calculate_bc(impacts)

        # BC prioritaire - seuil strict
        if bc_score >= self.bc_threshold:
            return ValidationResult(
                passed=True,
                score=bc_score,
                reason=f"BC maximisé: {bc_score:.2f}",
                axiome_type=AxiomeType.A4_BENEFICE_COMMUN,
                metadata={
                    "bc_score": bc_score,
                    "action_type": action.get("type", "unknown"),
                    "scope": action.get("scope", "unknown"),
                    "impacts_breakdown": impacts,
                },
            )

        return ValidationResult(
            passed=False,
            score=bc_score,
            reason=f"BC insuffisant: {bc_score:.2f} < {self.bc_threshold} - Action à recalibrer",
            axiome_type=AxiomeType.A4_BENEFICE_COMMUN,
            metadata={
                "bc_score": bc_score,
                "gap_to_threshold": self.bc_threshold - bc_score,
                "recommendation": self._generate_bc_recommendation(impacts),
            },
        )

    def a5_tensions_coordonnees(
        self, tension: Tuple[str, str], context: Dict[str, Any]
    ) -> ValidationResult:
        """
        A5: TENSIONS = COORDONNÉES - Navigation > Résolution.

        Principe: Les paradoxes sont des points de navigation dynamique,
        pas des problèmes à résoudre définitivement.

        Les tensions fondamentales (liberté/sécurité, individu/collectif)
        ne doivent pas être "résolues" mais navigées intelligemment
        selon le contexte.

        Args:
            tension: Tuple (pole_a, pole_b) définissant l'axe de tension
            context: Contexte pour déterminer position optimale
                - 'urgency': float - urgence (0.0-1.0)
                - 'stakes': str - enjeux (low, medium, high, critical)
                - 'domain': str - domaine (personal, professional, social)
                - 'history': List[str] - historique décisions similaires

        Returns:
            ValidationResult avec position de navigation

        Example:
            >>> axiomes = AxiomesPT()
            >>> result = axiomes.a5_tensions_coordonnees(
            ...     tension=('liberté', 'sécurité'),
            ...     context={'stakes': 'high', 'domain': 'social'}
            ... )
        """
        if not tension or len(tension) != 2:
            return ValidationResult(
                passed=False,
                score=0.0,
                reason="Tension mal définie - nécessite exactement 2 pôles",
                axiome_type=AxiomeType.A5_TENSIONS_COORDONNEES,
            )

        # Cartographie l'axe de tension
        axis = self._map_tension_axis(tension)

        # Détermine position optimale contextuelle
        optimal_position = self._navigate_tension(axis, context)

        return ValidationResult(
            passed=True,
            score=optimal_position.stability_score,
            reason=f"Navigation: {optimal_position.description}",
            axiome_type=AxiomeType.A5_TENSIONS_COORDONNEES,
            metadata={
                "pole_a": tension[0],
                "pole_b": tension[1],
                "position": optimal_position.position,
                "stability": optimal_position.stability_score,
            },
        )

    def a6_effets_prioritaires(
        self, intention: str, actual_effects: List[str]
    ) -> ValidationResult:
        """
        A6: EFFETS > INTENTIONS - Pragmatisme Radical.

        Principe: Juger par les outcomes réels, pas les intentions déclarées.

        Les bonnes intentions ne suffisent pas. Seuls les effets
        réels comptent pour évaluer une action ou une décision.

        Args:
            intention: Intention déclarée
            actual_effects: Liste des effets mesurés réellement

        Returns:
            ValidationResult basé sur les effets

        Example:
            >>> axiomes = AxiomesPT()
            >>> result = axiomes.a6_effets_prioritaires(
            ...     intention="Aider l'équipe",
            ...     actual_effects=[
            ...         "Productivité augmentée de 20%",
            ...         "Moral équipe amélioré",
            ...         "Un membre surchargé temporairement"
            ...     ]
            ... )
        """
        if not actual_effects:
            return ValidationResult(
                passed=False,
                score=0.0,
                reason="Aucun effet mesuré - impossible d'évaluer",
                axiome_type=AxiomeType.A6_EFFETS_PRIORITAIRES,
                metadata={"intention": intention},
            )

        # Évalue effets indépendamment des intentions
        effects_score = self._evaluate_effects(actual_effects)

        # Compare intention vs réalité
        alignment = self._measure_alignment(intention, actual_effects)

        passed = effects_score >= 0.8

        return ValidationResult(
            passed=passed,
            score=effects_score,
            reason=f"Effets: {effects_score:.2f} | Alignment intention: {alignment:.2f}",
            axiome_type=AxiomeType.A6_EFFETS_PRIORITAIRES,
            metadata={
                "intention": intention,
                "effects_count": len(actual_effects),
                "effects_score": effects_score,
                "alignment_score": alignment,
                "priority": "effects" if effects_score != alignment else "aligned",
            },
        )

    def validate_response_complete(
        self, response_data: Dict[str, Any]
    ) -> Dict[str, ValidationResult]:
        """
        Validation complète par les 6 axiomes.

        Exécute tous les 6 axiomes sur une response proposée.
        Utilisé avant toute production PT-aligned.

        Args:
            response_data: Données de la response à valider
                - 'perspectives': List[str] pour A1
                - 'intuition': str pour A2
                - 'confidence': float pour A2
                - 'evidence': Dict pour A2
                - 'truth_claims': List[Dict] pour A3
                - 'action': Dict pour A4
                - 'impacts': Dict pour A4
                - 'tension': Tuple[str, str] pour A5
                - 'context': Dict pour A5
                - 'intention': str pour A6
                - 'actual_effects': List[str] pour A6

        Returns:
            Dict[axiome_name, ValidationResult] avec résultats 6 axiomes
        """
        results: Dict[str, ValidationResult] = {
            "A1_coherent": self.a1_reel_coherent(
                response_data.get("perspectives", [])
            ),
            "A2_nous": self.a2_nous(
                response_data.get("intuition", ""),
                response_data.get("confidence", 0.5),
                response_data.get("evidence", {}),
            ),
            "A3_fv": self.a3_fonctions_verites_multiples(
                response_data.get("truth_claims", [])
            ),
            "A4_bc": self.a4_benefice_commun(
                response_data.get("action", {}),
                response_data.get("impacts", {}),
            ),
            "A5_tensions": self.a5_tensions_coordonnees(
                response_data.get("tension", ("", "")),
                response_data.get("context", {}),
            ),
            "A6_effets": self.a6_effets_prioritaires(
                response_data.get("intention", ""),
                response_data.get("actual_effects", []),
            ),
        }

        return results

    def get_overall_cig(self, results: Dict[str, ValidationResult]) -> float:
        """
        Calcule le CIG global basé sur les 6 axiomes.

        Args:
            results: Résultats de validate_response_complete()

        Returns:
            Score CIG entre 0.0 et 1.0
        """
        if not results:
            return 0.0

        scores = [r.score for r in results.values()]
        return sum(scores) / len(scores)

    # ===== MÉTHODES PRIVÉES D'IMPLÉMENTATION =====

    def _detect_contradictions(
        self, perspectives: List[str]
    ) -> List[Tuple[int, int, str]]:
        """
        Détecte les contradictions apparentes entre perspectives.

        Args:
            perspectives: Liste de perspectives

        Returns:
            Liste de tuples (index1, index2, type_contradiction)
        """
        contradictions: List[Tuple[int, int, str]] = []

        for i, p1 in enumerate(perspectives):
            for j, p2 in enumerate(perspectives[i + 1 :], start=i + 1):
                p1_lower = p1.lower()
                p2_lower = p2.lower()

                for marker_a, marker_b in self.CONTRADICTION_MARKERS:
                    if (marker_a in p1_lower and marker_b in p2_lower) or (
                        marker_b in p1_lower and marker_a in p2_lower
                    ):
                        contradictions.append((i, j, f"{marker_a}/{marker_b}"))

        return contradictions

    def _synthesize_perspectives(
        self, perspectives: List[str], contradictions: List[Tuple[int, int, str]]
    ) -> SynthesisResult:
        """
        Génère une synthèse intégrative des perspectives.

        Args:
            perspectives: Liste de perspectives
            contradictions: Contradictions détectées

        Returns:
            SynthesisResult avec synthèse et score
        """
        # Calcule score de base inversement proportionnel aux contradictions
        base_score = max(0.5, 1.0 - (len(contradictions) * 0.1))

        # Tente d'intégrer les perspectives contradictoires
        integrated = []
        remaining_tensions = []

        for p in perspectives:
            integrated.append(p)

        for i, j, contradiction_type in contradictions:
            # Crée une tension à naviguer plutôt qu'à résoudre
            remaining_tensions.append(
                (perspectives[i][:50], perspectives[j][:50])
            )

        # Génère synthèse textuelle
        if len(perspectives) == 2:
            synthesis_text = (
                f"Intégration: {perspectives[0][:30]}... ET {perspectives[1][:30]}... "
                f"comme aspects complémentaires"
            )
        else:
            synthesis_text = (
                f"Intégration de {len(perspectives)} perspectives "
                f"avec {len(remaining_tensions)} tensions navigables"
            )

        # Ajuste score selon résolution
        resolution_bonus = 0.1 * (1 - len(remaining_tensions) / max(1, len(contradictions)))
        final_score = min(1.0, base_score + resolution_bonus)

        return SynthesisResult(
            coherence_score=final_score,
            result=synthesis_text,
            integrated_perspectives=integrated,
            remaining_tensions=remaining_tensions,
        )

    def _calibrate_confidence(
        self, confidence: float, evidence: Dict[str, Any]
    ) -> float:
        """
        Calibre la confidence basée sur l'evidence.

        Args:
            confidence: Confiance initiale
            evidence: Evidence (supporting, contradicting, track_record)

        Returns:
            Confiance calibrée
        """
        supporting = evidence.get("supporting", [])
        contradicting = evidence.get("contradicting", [])
        track_record = evidence.get("track_record", 0.5)

        # Facteur support
        support_factor = min(1.0, len(supporting) * 0.15)

        # Facteur contradiction (négatif)
        contradiction_factor = min(0.5, len(contradicting) * 0.1)

        # Intégration avec poids
        calibrated = (
            confidence * (1 - self.calibration_weight)
            + track_record * self.calibration_weight * 0.5
            + support_factor * self.calibration_weight * 0.3
            - contradiction_factor * self.calibration_weight * 0.2
        )

        return max(0.0, min(1.0, calibrated))

    def _contextualize_truths(
        self, truth_claims: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        Contextualise les vérités dans leurs fonctions.

        Args:
            truth_claims: Liste des revendications

        Returns:
            Liste enrichie avec contexte
        """
        contextualized = []

        for claim in truth_claims:
            enriched = claim.copy()
            function_type = claim.get("function_type", "unknown")

            # Définit domaine de validité selon type
            validity_domains = {
                "scientific": ["empirical", "measurable", "falsifiable"],
                "experiential": ["subjective", "meaningful", "transformative"],
                "moral": ["normative", "social", "actionable"],
                "aesthetic": ["subjective", "cultural", "evaluative"],
                "pragmatic": ["functional", "contextual", "effective"],
            }

            enriched["validity_domain"] = validity_domains.get(
                function_type, ["general"]
            )
            contextualized.append(enriched)

        return contextualized

    def _check_compatibility(
        self, contextualized: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Vérifie la compatibilité inter-contextes.

        Args:
            contextualized: Vérités contextualisées

        Returns:
            Dict avec 'compatible', 'function_types', 'contexts', 'conflicts'
        """
        function_types = set()
        contexts = set()
        conflicts = []

        for claim in contextualized:
            ft = claim.get("function_type", "unknown")
            ctx = claim.get("context", "unknown")
            function_types.add(ft)
            contexts.add(ctx)

        # Vérifie conflits entre mêmes types/contextes
        by_type: Dict[str, List[Dict[str, Any]]] = {}
        for claim in contextualized:
            ft = claim.get("function_type", "unknown")
            if ft not in by_type:
                by_type[ft] = []
            by_type[ft].append(claim)

        for ft, claims in by_type.items():
            if len(claims) > 1:
                # Même type: vérifier compatibilité
                for i, c1 in enumerate(claims):
                    for c2 in claims[i + 1 :]:
                        if c1.get("context") == c2.get("context"):
                            # Même contexte: conflit potentiel
                            conflicts.append(
                                f"{c1.get('claim', '')[:30]} vs {c2.get('claim', '')[:30]}"
                            )

        return {
            "compatible": len(conflicts) == 0,
            "function_types": list(function_types),
            "contexts": list(contexts),
            "conflicts": conflicts,
        }

    def _calculate_bc(self, impacts: Dict[str, float]) -> float:
        """
        Calcule le score Bénéfice Commun.

        Formule: weighted(collective, long_term) > weighted(individual, short_term)

        Args:
            impacts: Dict avec collective, individual, long_term, short_term

        Returns:
            Score BC entre 0.0 et 1.0
        """
        collective = impacts.get("collective", 0.5)
        individual = impacts.get("individual", 0.5)
        long_term = impacts.get("long_term", 0.5)
        short_term = impacts.get("short_term", 0.5)

        # Poids: collectif et long terme prioritaires
        bc_score = (
            collective * 0.35
            + long_term * 0.30
            + individual * 0.20
            + short_term * 0.15
        )

        return bc_score

    def _generate_bc_recommendation(self, impacts: Dict[str, float]) -> str:
        """
        Génère recommandation pour améliorer BC.

        Args:
            impacts: Impacts actuels

        Returns:
            Recommandation textuelle
        """
        recommendations = []

        if impacts.get("collective", 0) < 0.7:
            recommendations.append("Augmenter bénéfice collectif")
        if impacts.get("long_term", 0) < 0.7:
            recommendations.append("Considérer impacts long terme")
        if impacts.get("individual", 0) > impacts.get("collective", 0):
            recommendations.append("Rééquilibrer individuel/collectif")

        return " | ".join(recommendations) if recommendations else "BC proche seuil"

    def _map_tension_axis(self, tension: Tuple[str, str]) -> Dict[str, Any]:
        """
        Cartographie l'axe de tension.

        Args:
            tension: (pole_a, pole_b)

        Returns:
            Dict avec caractéristiques de l'axe
        """
        known_tensions = {
            ("liberté", "sécurité"): {"type": "foundational", "navigate": True},
            ("individuel", "collectif"): {"type": "social", "navigate": True},
            ("court terme", "long terme"): {"type": "temporal", "navigate": True},
            ("action", "réflexion"): {"type": "operational", "navigate": True},
            ("structure", "flexibilité"): {"type": "organizational", "navigate": True},
        }

        # Normalise pour recherche
        normalized = (tension[0].lower(), tension[1].lower())
        reversed_normalized = (tension[1].lower(), tension[0].lower())

        axis_info = known_tensions.get(
            normalized,
            known_tensions.get(reversed_normalized, {"type": "custom", "navigate": True}),
        )

        return {
            "pole_a": tension[0],
            "pole_b": tension[1],
            "type": axis_info["type"],
            "navigable": axis_info["navigate"],
        }

    def _navigate_tension(
        self, axis: Dict[str, Any], context: Dict[str, Any]
    ) -> TensionPosition:
        """
        Détermine la position optimale de navigation.

        Args:
            axis: Axe de tension cartographié
            context: Contexte actuel

        Returns:
            TensionPosition avec position recommandée
        """
        urgency = context.get("urgency", 0.5)
        stakes = context.get("stakes", "medium")
        domain = context.get("domain", "general")

        # Calcule position sur axe (-1.0 à +1.0)
        # Urgence haute: tend vers pôle A (souvent action/sécurité)
        # Stakes hauts: tend vers centre (prudence)
        stakes_values = {"low": 0.2, "medium": 0.5, "high": 0.7, "critical": 0.9}
        stakes_factor = stakes_values.get(stakes, 0.5)

        position = (urgency - 0.5) * (1 - stakes_factor)

        # Stabilité inversement proportionnelle à l'extrémité
        stability = 1.0 - abs(position) * 0.5

        # Description contextuelle
        if abs(position) < 0.2:
            desc = f"Équilibre dynamique {axis['pole_a']}/{axis['pole_b']}"
        elif position < 0:
            desc = f"Légère priorité {axis['pole_a']} (contexte: {domain})"
        else:
            desc = f"Légère priorité {axis['pole_b']} (contexte: {domain})"

        return TensionPosition(
            pole_a=axis["pole_a"],
            pole_b=axis["pole_b"],
            position=position,
            stability_score=stability,
            description=desc,
        )

    def _evaluate_effects(self, effects: List[str]) -> float:
        """
        Évalue la qualité des effets.

        Args:
            effects: Liste d'effets observés

        Returns:
            Score entre 0.0 et 1.0
        """
        if not effects:
            return 0.0

        positive_markers = [
            "augmenté", "amélioré", "réussi", "efficace", "positif",
            "croissance", "succès", "optimisé", "bénéfique",
        ]
        negative_markers = [
            "diminué", "dégradé", "échoué", "inefficace", "négatif",
            "déclin", "échec", "problème", "surchargé",
        ]

        positive_count = 0
        negative_count = 0

        for effect in effects:
            effect_lower = effect.lower()
            for marker in positive_markers:
                if marker in effect_lower:
                    positive_count += 1
                    break
            for marker in negative_markers:
                if marker in effect_lower:
                    negative_count += 1
                    break

        total = len(effects)
        if total == 0:
            return 0.5

        # Score basé sur ratio positif/total avec pénalité négatifs
        base_score = (positive_count / total) if total > 0 else 0.5
        penalty = (negative_count / total) * 0.3 if total > 0 else 0

        return max(0.0, min(1.0, base_score - penalty + 0.3))

    def _measure_alignment(self, intention: str, effects: List[str]) -> float:
        """
        Mesure l'alignement intention-effets.

        Args:
            intention: Intention déclarée
            effects: Effets observés

        Returns:
            Score d'alignement entre 0.0 et 1.0
        """
        if not intention or not effects:
            return 0.5

        intention_words = set(intention.lower().split())
        effects_text = " ".join(effects).lower()
        effects_words = set(effects_text.split())

        # Intersection sémantique simple
        common = intention_words & effects_words
        alignment = len(common) / max(len(intention_words), 1)

        # Normalise
        return min(1.0, alignment * 2 + 0.3)


# ===== TESTS UNITAIRES =====


def test_axiomes() -> None:
    """Tests de validation des 6 axiomes."""
    axiomes = AxiomesPT()

    # Test A1: Synthèse perspectives
    result_a1 = axiomes.a1_reel_coherent(
        ["Liberté individuelle cruciale", "Cohésion collective nécessaire"]
    )
    assert result_a1.score >= 0.7, "A1 devrait synthétiser liberté/collectif"
    print(f"✓ A1 Réel Cohérent: {result_a1.score:.2f} - {result_a1.reason}")

    # Test A2: Intuition calibrée
    result_a2 = axiomes.a2_nous(
        intuition="Ce projet semble risqué",
        confidence=0.7,
        evidence={
            "supporting": ["délais serrés", "équipe nouvelle"],
            "track_record": 0.8,
        },
    )
    print(f"✓ A2 Noûs: {result_a2.score:.2f} - {result_a2.reason}")

    # Test A3: Fonctions-vérités
    result_a3 = axiomes.a3_fonctions_verites_multiples(
        [
            {
                "claim": "L'eau bout à 100°C",
                "context": "physique",
                "function_type": "scientific",
            },
            {
                "claim": "L'eau purifie symboliquement",
                "context": "rituel",
                "function_type": "experiential",
            },
        ]
    )
    assert result_a3.passed, "A3 devrait intégrer vérités compatibles"
    print(f"✓ A3 Fonctions-Vérités: {result_a3.score:.2f} - {result_a3.reason}")

    # Test A4: BC validation
    result_a4 = axiomes.a4_benefice_commun(
        action={"type": "open_source", "scope": "community"},
        impacts={
            "collective": 0.95,
            "individual": 0.70,
            "long_term": 0.90,
            "short_term": 0.60,
        },
    )
    assert result_a4.passed, "A4 devrait valider action BC-high"
    print(f"✓ A4 Bénéfice Commun: {result_a4.score:.2f} - {result_a4.reason}")

    # Test A5: Navigation tensions
    result_a5 = axiomes.a5_tensions_coordonnees(
        tension=("liberté", "sécurité"),
        context={"stakes": "high", "urgency": 0.6, "domain": "social"},
    )
    assert result_a5.passed, "A5 devrait permettre navigation"
    print(f"✓ A5 Tensions Coordonnées: {result_a5.score:.2f} - {result_a5.reason}")

    # Test A6: Effets prioritaires
    result_a6 = axiomes.a6_effets_prioritaires(
        intention="Améliorer productivité équipe",
        actual_effects=[
            "Productivité augmentée de 20%",
            "Moral équipe amélioré",
            "Collaboration renforcée",
        ],
    )
    assert result_a6.passed, "A6 devrait valider effets positifs"
    print(f"✓ A6 Effets Prioritaires: {result_a6.score:.2f} - {result_a6.reason}")

    # Test validation complète
    complete_data = {
        "perspectives": ["Vue A", "Vue B"],
        "intuition": "Bonne direction",
        "confidence": 0.75,
        "evidence": {"supporting": ["data1"], "track_record": 0.8},
        "truth_claims": [
            {"claim": "Fait établi", "context": "science", "function_type": "scientific"}
        ],
        "action": {"type": "contribution", "scope": "community"},
        "impacts": {
            "collective": 0.9,
            "individual": 0.7,
            "long_term": 0.85,
            "short_term": 0.6,
        },
        "tension": ("innovation", "stabilité"),
        "context": {"stakes": "medium"},
        "intention": "Contribuer positivement",
        "actual_effects": ["Impact positif mesuré", "Amélioration visible"],
    }

    results = axiomes.validate_response_complete(complete_data)
    cig = axiomes.get_overall_cig(results)
    print(f"\n✓ Validation Complète - CIG: {cig:.2f}")

    for name, result in results.items():
        status = "✓" if result.passed else "✗"
        print(f"  {status} {name}: {result.score:.2f}")

    print("\n✓ Tous les tests axiomes passés!")


if __name__ == "__main__":
    test_axiomes()
