"""
Tests unitaires pour core/axiomes.py

Tests des 6 axiomes du Pragmatisme Transcendant.
"""

import pytest
from core.axiomes import AxiomesPT, AxiomeType, ValidationResult


class TestValidationResult:
    """Tests pour ValidationResult."""

    def test_valid_creation(self) -> None:
        """Test création valide."""
        result = ValidationResult(
            passed=True,
            score=0.85,
            reason="Test reason",
            axiome_type=AxiomeType.A1_REEL_COHERENT,
        )
        assert result.passed is True
        assert result.score == 0.85
        assert result.axiome_type == AxiomeType.A1_REEL_COHERENT

    def test_score_validation(self) -> None:
        """Test validation du score."""
        with pytest.raises(ValueError):
            ValidationResult(passed=True, score=1.5, reason="Invalid score")

        with pytest.raises(ValueError):
            ValidationResult(passed=True, score=-0.1, reason="Invalid score")


class TestA1ReelCoherent:
    """Tests pour Axiome A1: Réel Cohérent."""

    def test_empty_perspectives(self) -> None:
        """Test avec liste vide."""
        axiomes = AxiomesPT()
        result = axiomes.a1_reel_coherent([])
        assert result.passed is True
        assert result.score == 1.0

    def test_single_perspective(self) -> None:
        """Test avec perspective unique."""
        axiomes = AxiomesPT()
        result = axiomes.a1_reel_coherent(["Unique perspective"])
        assert result.passed is True
        assert result.score == 1.0

    def test_coherent_perspectives(self) -> None:
        """Test perspectives cohérentes."""
        axiomes = AxiomesPT()
        result = axiomes.a1_reel_coherent([
            "La qualité est importante",
            "L'efficacité compte aussi",
        ])
        assert result.passed is True
        assert result.score >= 0.85

    def test_contradictory_perspectives(self) -> None:
        """Test perspectives contradictoires."""
        axiomes = AxiomesPT()
        result = axiomes.a1_reel_coherent([
            "Tout est toujours possible",
            "Rien n'est jamais certain",
        ])
        # Devrait tenter synthèse
        assert result.axiome_type == AxiomeType.A1_REEL_COHERENT

    def test_integration_liberty_collective(self) -> None:
        """Test intégration liberté/collectif."""
        axiomes = AxiomesPT()
        result = axiomes.a1_reel_coherent([
            "Liberté individuelle cruciale",
            "Cohésion collective nécessaire",
        ])
        assert result.score >= 0.7


class TestA2Nous:
    """Tests pour Axiome A2: Noûs."""

    def test_empty_intuition(self) -> None:
        """Test intuition vide."""
        axiomes = AxiomesPT()
        result = axiomes.a2_nous("", 0.5, {})
        assert result.passed is False
        assert result.score == 0.0

    def test_calibrated_intuition(self) -> None:
        """Test intuition bien calibrée."""
        axiomes = AxiomesPT()
        result = axiomes.a2_nous(
            intuition="Ce projet va réussir",
            confidence=0.8,
            evidence={
                "supporting": ["équipe compétente", "ressources suffisantes"],
                "track_record": 0.85,
            },
        )
        assert result.axiome_type == AxiomeType.A2_NOUS
        assert result.score > 0.5

    def test_uncalibrated_intuition(self) -> None:
        """Test intuition mal calibrée."""
        axiomes = AxiomesPT()
        result = axiomes.a2_nous(
            intuition="Feeling vague",
            confidence=0.3,
            evidence={},
        )
        assert result.score < 0.75


class TestA3FonctionsVerites:
    """Tests pour Axiome A3: Fonctions-Vérités Multiples."""

    def test_empty_claims(self) -> None:
        """Test sans claims."""
        axiomes = AxiomesPT()
        result = axiomes.a3_fonctions_verites_multiples([])
        assert result.passed is True
        assert result.score == 1.0

    def test_compatible_truths(self) -> None:
        """Test vérités compatibles."""
        axiomes = AxiomesPT()
        result = axiomes.a3_fonctions_verites_multiples([
            {
                "claim": "L'eau bout à 100°C au niveau de la mer",
                "context": "physique",
                "function_type": "scientific",
            },
            {
                "claim": "L'eau symbolise la purification",
                "context": "spirituel",
                "function_type": "experiential",
            },
        ])
        assert result.passed is True
        assert result.score >= 0.9


class TestA4BeneficeCommun:
    """Tests pour Axiome A4: Bénéfice Commun."""

    def test_high_bc_action(self) -> None:
        """Test action BC élevé."""
        axiomes = AxiomesPT()
        result = axiomes.a4_benefice_commun(
            action={"type": "open_source", "scope": "community"},
            impacts={
                "collective": 0.95,
                "individual": 0.80,
                "long_term": 0.90,
                "short_term": 0.70,
            },
        )
        assert result.passed is True
        assert result.score >= 0.85

    def test_low_bc_action(self) -> None:
        """Test action BC faible."""
        axiomes = AxiomesPT()
        result = axiomes.a4_benefice_commun(
            action={"type": "profit_only", "scope": "individual"},
            impacts={
                "collective": 0.20,
                "individual": 0.90,
                "long_term": 0.30,
                "short_term": 0.80,
            },
        )
        assert result.passed is False
        assert result.score < 0.85

    def test_bc_threshold_custom(self) -> None:
        """Test seuil BC personnalisé."""
        axiomes = AxiomesPT(bc_threshold=0.70)
        result = axiomes.a4_benefice_commun(
            action={"type": "moderate"},
            impacts={
                "collective": 0.70,
                "individual": 0.60,
                "long_term": 0.65,
                "short_term": 0.70,
            },
        )
        # Avec seuil plus bas, devrait passer
        assert result.axiome_type == AxiomeType.A4_BENEFICE_COMMUN


class TestA5TensionsCoordonnees:
    """Tests pour Axiome A5: Tensions = Coordonnées."""

    def test_invalid_tension(self) -> None:
        """Test tension mal définie."""
        axiomes = AxiomesPT()
        result = axiomes.a5_tensions_coordonnees(
            tension=("seul_pole",),  # type: ignore
            context={},
        )
        assert result.passed is False

    def test_known_tension(self) -> None:
        """Test tension connue."""
        axiomes = AxiomesPT()
        result = axiomes.a5_tensions_coordonnees(
            tension=("liberté", "sécurité"),
            context={"stakes": "high", "urgency": 0.6},
        )
        assert result.passed is True
        assert "Navigation" in result.reason

    def test_custom_tension(self) -> None:
        """Test tension personnalisée."""
        axiomes = AxiomesPT()
        result = axiomes.a5_tensions_coordonnees(
            tension=("innovation", "tradition"),
            context={"stakes": "medium", "domain": "cultural"},
        )
        assert result.passed is True
        assert result.score > 0


class TestA6EffetsPrioritaires:
    """Tests pour Axiome A6: Effets > Intentions."""

    def test_no_effects(self) -> None:
        """Test sans effets mesurés."""
        axiomes = AxiomesPT()
        result = axiomes.a6_effets_prioritaires(
            intention="Bonne intention",
            actual_effects=[],
        )
        assert result.passed is False
        assert result.score == 0.0

    def test_positive_effects(self) -> None:
        """Test effets positifs."""
        axiomes = AxiomesPT()
        result = axiomes.a6_effets_prioritaires(
            intention="Améliorer la productivité",
            actual_effects=[
                "Productivité augmentée de 30%",
                "Satisfaction équipe améliorée",
                "Qualité code optimisée",
            ],
        )
        assert result.passed is True
        assert result.score >= 0.8

    def test_negative_effects(self) -> None:
        """Test effets négatifs."""
        axiomes = AxiomesPT()
        result = axiomes.a6_effets_prioritaires(
            intention="Accélérer le développement",
            actual_effects=[
                "Qualité dégradée",
                "Équipe surchargée",
                "Bugs en production",
            ],
        )
        # Les effets négatifs diminuent le score
        assert result.score < 0.9


class TestValidationComplete:
    """Tests pour validation complète."""

    def test_complete_validation(self) -> None:
        """Test validation des 6 axiomes."""
        axiomes = AxiomesPT()

        response_data = {
            "perspectives": ["Vue A", "Vue B complémentaire"],
            "intuition": "Direction prometteuse",
            "confidence": 0.75,
            "evidence": {"supporting": ["data1"], "track_record": 0.8},
            "truth_claims": [
                {"claim": "Fait A", "context": "tech", "function_type": "scientific"}
            ],
            "action": {"type": "contribution", "scope": "team"},
            "impacts": {
                "collective": 0.85,
                "individual": 0.70,
                "long_term": 0.80,
                "short_term": 0.65,
            },
            "tension": ("qualité", "rapidité"),
            "context": {"stakes": "medium"},
            "intention": "Livrer valeur",
            "actual_effects": ["Valeur livrée", "Client satisfait"],
        }

        results = axiomes.validate_response_complete(response_data)

        assert len(results) == 6
        assert "A1_coherent" in results
        assert "A2_nous" in results
        assert "A3_fv" in results
        assert "A4_bc" in results
        assert "A5_tensions" in results
        assert "A6_effets" in results

    def test_overall_cig(self) -> None:
        """Test calcul CIG global."""
        axiomes = AxiomesPT()

        response_data = {
            "perspectives": ["Perspective unique"],
            "intuition": "Test",
            "confidence": 0.8,
            "evidence": {"supporting": ["x", "y"], "track_record": 0.9},
            "truth_claims": [],
            "action": {"type": "test"},
            "impacts": {
                "collective": 0.9,
                "individual": 0.8,
                "long_term": 0.85,
                "short_term": 0.7,
            },
            "tension": ("a", "b"),
            "context": {},
            "intention": "Tester",
            "actual_effects": ["Effet positif", "Résultat amélioré"],
        }

        results = axiomes.validate_response_complete(response_data)
        cig = axiomes.get_overall_cig(results)

        assert 0.0 <= cig <= 1.0


class TestAxiomesIntegration:
    """Tests d'intégration des axiomes."""

    def test_pt_aligned_response(self) -> None:
        """Test response alignée PT."""
        axiomes = AxiomesPT()

        # Response parfaitement alignée PT
        response_data = {
            "perspectives": [
                "Innovation nécessaire",
                "Stabilité importante",
            ],
            "intuition": "Équilibre possible",
            "confidence": 0.85,
            "evidence": {
                "supporting": ["cas similaires réussis", "compétences disponibles"],
                "track_record": 0.9,
            },
            "truth_claims": [
                {
                    "claim": "Innovation et stabilité compatibles",
                    "context": "développement",
                    "function_type": "pragmatic",
                }
            ],
            "action": {"type": "balanced_approach", "scope": "organization"},
            "impacts": {
                "collective": 0.90,
                "individual": 0.80,
                "long_term": 0.95,
                "short_term": 0.70,
            },
            "tension": ("innovation", "stabilité"),
            "context": {"stakes": "high", "domain": "tech"},
            "intention": "Créer valeur durable",
            "actual_effects": [
                "Innovation réussie",
                "Stabilité maintenue",
                "Équipe engagée",
            ],
        }

        results = axiomes.validate_response_complete(response_data)
        cig = axiomes.get_overall_cig(results)

        # CIG devrait être élevé pour response PT-aligned
        assert cig >= 0.7, f"CIG {cig} insuffisant pour response PT-aligned"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
